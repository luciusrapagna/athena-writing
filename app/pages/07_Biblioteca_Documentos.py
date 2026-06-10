import streamlit as st
import sqlite3
import shutil
from pathlib import Path
from datetime import datetime

import pandas as pd
from docx import Document

try:
    import fitz
except Exception:
    fitz = None

BASE = Path(__file__).resolve().parents[1]
DB = BASE / "db" / "athena_writing.db"
STORAGE = BASE.parents[0] / "storage" / "documentos"

st.set_page_config(page_title="Biblioteca de Documentos", layout="wide")

st.title("📚 Biblioteca de Documentos Científicos")
st.markdown("Cadastre artigos, TCCs, monografias, dissertações, teses e projetos completos no banco do ATHENA Writing.")

STORAGE.mkdir(parents=True, exist_ok=True)

def extrair_texto_pdf(path):
    if fitz is None:
        return ""
    texto = []
    doc = fitz.open(path)
    for page in doc:
        texto.append(page.get_text())
    doc.close()
    return "\n".join(texto)

def extrair_texto_docx(path):
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])

def extrair_texto_simples(path):
    return Path(path).read_text(encoding="utf-8", errors="ignore")

def salvar_documento(dados):
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("""
        INSERT INTO documentos
        (titulo, tipo, area, autores, ano, instituicao, palavras_chave, resumo, caminho_arquivo, texto_completo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        dados["titulo"], dados["tipo"], dados["area"], dados["autores"], dados["ano"],
        dados["instituicao"], dados["palavras_chave"], dados["resumo"],
        dados["caminho_arquivo"], dados["texto_completo"]
    ))
    con.commit()
    con.close()

def listar_documentos():
    con = sqlite3.connect(DB)
    df = pd.read_sql_query("""
        SELECT id, titulo, tipo, area, autores, ano, instituicao, criado_em
        FROM documentos
        ORDER BY id DESC
    """, con)
    con.close()
    return df

with st.form("form_upload_documento"):
    col1, col2 = st.columns(2)

    with col1:
        titulo = st.text_input("Título do documento")
        tipo = st.selectbox(
            "Tipo",
            ["ARTIGO", "TCC", "MONOGRAFIA", "DISSERTAÇÃO", "TESE", "PROJETO", "RESUMO EXPANDIDO", "CAPÍTULO", "LIVRO", "OUTRO"]
        )
        area = st.text_input("Área / tema")

    with col2:
        autores = st.text_input("Autores")
        ano = st.text_input("Ano")
        instituicao = st.text_input("Instituição")

    palavras_chave = st.text_input("Palavras-chave")
    resumo = st.text_area("Resumo ou observações", height=120)

    arquivo = st.file_uploader(
        "Enviar documento",
        type=["pdf", "docx", "txt", "md"]
    )

    enviar = st.form_submit_button("Salvar no banco ATHENA Writing")

if enviar:
    if not titulo or not arquivo:
        st.error("Informe pelo menos o título e envie um arquivo.")
    else:
        ext = Path(arquivo.name).suffix.lower()
        nome_seguro = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{arquivo.name}".replace(" ", "_")
        destino = STORAGE / nome_seguro

        with open(destino, "wb") as f:
            shutil.copyfileobj(arquivo, f)

        if ext == ".pdf":
            texto = extrair_texto_pdf(destino)
        elif ext == ".docx":
            texto = extrair_texto_docx(destino)
        elif ext in [".txt", ".md"]:
            texto = extrair_texto_simples(destino)
        else:
            texto = ""

        salvar_documento({
            "titulo": titulo,
            "tipo": tipo,
            "area": area,
            "autores": autores,
            "ano": ano,
            "instituicao": instituicao,
            "palavras_chave": palavras_chave,
            "resumo": resumo,
            "caminho_arquivo": str(destino),
            "texto_completo": texto
        })

        st.success("Documento salvo com sucesso no banco ATHENA Writing.")
        st.info(f"Caracteres extraídos: {len(texto)}")

st.divider()
st.subheader("Documentos cadastrados")

try:
    df = listar_documentos()
    st.dataframe(df, use_container_width=True)
except Exception as e:
    st.warning(f"Ainda não foi possível listar documentos: {e}")
