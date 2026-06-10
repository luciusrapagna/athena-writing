import sqlite3
import pickle
from pathlib import Path
from typing import List, Dict, Any

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

DB = Path("app/db/athena_writing.db")
MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)
    return _model

def conectar():
    return sqlite3.connect(DB)

def criar_tabela_embeddings():
    con = conectar()
    cur = con.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS embeddings_trechos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        trecho_id INTEGER NOT NULL UNIQUE,
        embedding BLOB NOT NULL,
        modelo TEXT NOT NULL,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(trecho_id) REFERENCES trechos_cientificos(id)
    )
    """)
    con.commit()
    con.close()

def listar_trechos_sem_embedding():
    con = conectar()
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute("""
        SELECT t.id, t.conteudo
        FROM trechos_cientificos t
        LEFT JOIN embeddings_trechos e ON e.trecho_id = t.id
        WHERE e.id IS NULL
          AND t.conteudo IS NOT NULL
          AND LENGTH(TRIM(t.conteudo)) > 30
    """)
    rows = [dict(r) for r in cur.fetchall()]
    con.close()
    return rows

def indexar_trechos():
    criar_tabela_embeddings()
    trechos = listar_trechos_sem_embedding()

    if not trechos:
        return 0

    model = get_model()
    textos = [t["conteudo"] for t in trechos]
    embeddings = model.encode(textos, normalize_embeddings=True)

    con = conectar()
    cur = con.cursor()

    for trecho, emb in zip(trechos, embeddings):
        blob = pickle.dumps(np.array(emb, dtype=np.float32))
        cur.execute("""
            INSERT OR REPLACE INTO embeddings_trechos
            (trecho_id, embedding, modelo)
            VALUES (?, ?, ?)
        """, (trecho["id"], blob, MODEL_NAME))

    con.commit()
    con.close()
    return len(trechos)

def buscar_semantico(consulta: str, top_k: int = 10) -> List[Dict[str, Any]]:
    criar_tabela_embeddings()

    consulta = (consulta or "").strip()
    if not consulta:
        return []

    con = conectar()
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute("""
        SELECT
            t.id AS trecho_id,
            t.documento_id,
            t.tipo_trecho,
            t.titulo,
            t.area,
            t.conteudo,
            t.palavras_chave,
            d.titulo AS documento_titulo,
            d.autores,
            d.ano,
            d.tipo AS tipo_documento,
            e.embedding
        FROM embeddings_trechos e
        JOIN trechos_cientificos t ON t.id = e.trecho_id
        LEFT JOIN documentos d ON d.id = t.documento_id
    """)

    rows = cur.fetchall()
    con.close()

    if not rows:
        return []

    model = get_model()
    q_emb = model.encode([consulta], normalize_embeddings=True)

    matriz = []
    dados = []

    for r in rows:
        emb = pickle.loads(r["embedding"])
        matriz.append(emb)
        item = dict(r)
        item.pop("embedding", None)
        dados.append(item)

    matriz = np.vstack(matriz)
    sims = cosine_similarity(q_emb, matriz)[0]

    ordenados = np.argsort(sims)[::-1][:top_k]

    resultados = []
    for idx in ordenados:
        item = dados[idx]
        item["score"] = float(sims[idx])
        resultados.append(item)

    return resultados

def estatisticas_embeddings():
    criar_tabela_embeddings()
    con = conectar()
    cur = con.cursor()

    cur.execute("SELECT COUNT(*) FROM trechos_cientificos")
    total_trechos = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM embeddings_trechos")
    total_embeddings = cur.fetchone()[0]

    con.close()

    return {
        "total_trechos": total_trechos,
        "total_embeddings": total_embeddings,
        "pendentes": max(total_trechos - total_embeddings, 0)
    }
