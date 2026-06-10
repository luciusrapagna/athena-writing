import re
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "db" / "athena_writing.db"

INICIOS_RELEVANTES = [
    "trata-se de",
    "o presente estudo",
    "este estudo",
    "a presente pesquisa",
    "os dados foram",
    "a análise foi",
    "foram incluídos",
    "foram excluídos",
    "observou-se",
    "verificou-se",
    "identificou-se",
    "os resultados",
    "os achados",
    "tais resultados",
    "esses resultados",
    "conclui-se",
    "dessa forma",
    "portanto",
    "além disso",
    "em relação",
    "no que se refere",
    "corrobora",
    "diverge",
    "novos estudos",
]

def frases(texto):
    texto = re.sub(r"\s+", " ", texto or "").strip()
    partes = re.split(r"(?<=[.!?])\s+", texto)
    return [p.strip() for p in partes if 80 <= len(p.strip()) <= 450]

def categoria_por_trecho(tipo):
    tipo = (tipo or "").lower()
    if "metod" in tipo:
        return "metodologia"
    if "resultado" in tipo:
        return "resultados"
    if "discuss" in tipo:
        return "discussao"
    if "conclus" in tipo or "considera" in tipo:
        return "conclusao"
    if "introdu" in tipo or "resumo" in tipo:
        return "introducao"
    return "geral"

def relevante(frase):
    f = frase.lower()
    return any(inicio in f for inicio in INICIOS_RELEVANTES)

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

trechos = cur.execute("""
SELECT id, tipo_trecho, titulo, area, conteudo
FROM trechos_cientificos
WHERE conteudo IS NOT NULL AND length(conteudo) > 200
""").fetchall()

novos = 0

for trecho_id, tipo_trecho, titulo, area, conteudo in trechos:
    categoria = categoria_por_trecho(tipo_trecho)

    for frase in frases(conteudo):
        if not relevante(frase):
            continue

        existe = cur.execute("""
            SELECT COUNT(*) FROM padroes_escrita
            WHERE padrao = ?
        """, (frase,)).fetchone()[0]

        if existe:
            continue

        cur.execute("""
            INSERT INTO padroes_escrita
            (categoria, titulo, area, padrao, observacao, ativo)
            VALUES (?, ?, ?, ?, ?, 1)
        """, (
            categoria,
            f"Padrão extraído de: {titulo}",
            area,
            frase,
            f"Origem: trecho_id={trecho_id}; tipo={tipo_trecho}"
        ))

        novos += 1

con.commit()
con.close()

print(f"Trechos analisados: {len(trechos)}")
print(f"Novos padrões gravados: {novos}")
