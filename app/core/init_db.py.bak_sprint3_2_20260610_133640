import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "db" / "athena_writing.db"

def criar_banco():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS documentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        tipo TEXT NOT NULL,
        area TEXT,
        autores TEXT,
        ano TEXT,
        instituicao TEXT,
        palavras_chave TEXT,
        resumo TEXT,
        caminho_arquivo TEXT,
        texto_completo TEXT,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS secoes_documento (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        documento_id INTEGER NOT NULL,
        secao TEXT NOT NULL,
        conteudo TEXT NOT NULL,
        ordem INTEGER,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(documento_id) REFERENCES documentos(id)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS modelos_texto (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tipo TEXT NOT NULL,
        titulo TEXT,
        conteudo TEXT NOT NULL,
        area TEXT,
        ativo INTEGER DEFAULT 1,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS frases_cientificas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        categoria TEXT NOT NULL,
        frase TEXT NOT NULL,
        area TEXT,
        ativo INTEGER DEFAULT 1,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS projetos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        tema TEXT,
        problema TEXT,
        objetivo_geral TEXT,
        objetivos_especificos TEXT,
        tipo_estudo TEXT,
        populacao TEXT,
        amostra TEXT,
        variaveis TEXT,
        analise_estatistica TEXT,
        cep TEXT,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS producoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        projeto_id INTEGER,
        tipo_texto TEXT NOT NULL,
        texto TEXT NOT NULL,
        versao INTEGER DEFAULT 1,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(projeto_id) REFERENCES projetos(id)
    )
    """)

    con.commit()
    con.close()

if __name__ == "__main__":
    criar_banco()
    print(f"Banco criado em: {DB_PATH}")
