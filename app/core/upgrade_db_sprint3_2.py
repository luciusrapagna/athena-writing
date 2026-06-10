import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "db" / "athena_writing.db"

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS trechos_cientificos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    documento_id INTEGER,
    tipo_trecho TEXT NOT NULL,
    titulo TEXT,
    area TEXT,
    conteudo TEXT NOT NULL,
    palavras_chave TEXT,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(documento_id) REFERENCES documentos(id)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS padroes_escrita (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    categoria TEXT NOT NULL,
    titulo TEXT,
    area TEXT,
    padrao TEXT NOT NULL,
    observacao TEXT,
    ativo INTEGER DEFAULT 1,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

con.commit()
con.close()

print("Sprint 3.2 aplicado: trechos_cientificos e padroes_escrita criados.")
