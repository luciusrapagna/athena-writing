import streamlit as st
import sqlite3
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DB = BASE / "db" / "athena_writing.db"

st.set_page_config(page_title="Curadoria Científica", layout="wide")

st.title("🧪 Curadoria Científica")
st.markdown("Painel de auditoria da base científica do ATHENA Writing.")

def query(sql):
    con = sqlite3.connect(DB)
    df = pd.read_sql_query(sql, con)
    con.close()
    return df

def scalar(sql):
    con = sqlite3.connect(DB)
    cur = con.cursor()
    valor = cur.execute(sql).fetchone()[0]
    con.close()
    return valor

col1, col2, col3, col4 = st.columns(4)

col1.metric("Documentos", scalar("SELECT COUNT(*) FROM documentos"))
col2.metric("Trechos", scalar("SELECT COUNT(*) FROM trechos_cientificos"))
col3.metric("Padrões de Escrita", scalar("SELECT COUNT(*) FROM padroes_escrita"))
col4.metric("Produções", scalar("SELECT COUNT(*) FROM producoes"))

st.divider()

st.subheader("Distribuição por tipo de documento")
df_tipo = query("""
SELECT tipo, COUNT(*) AS total
FROM documentos
GROUP BY tipo
ORDER BY total DESC
""")
st.dataframe(df_tipo, use_container_width=True)

st.subheader("Distribuição por área")
df_area = query("""
SELECT COALESCE(NULLIF(area,''), 'Sem área') AS area, COUNT(*) AS total
FROM documentos
GROUP BY COALESCE(NULLIF(area,''), 'Sem área')
ORDER BY total DESC
""")
st.dataframe(df_area, use_container_width=True)

st.subheader("Trechos científicos extraídos")
df_trechos = query("""
SELECT tipo_trecho, COUNT(*) AS total
FROM trechos_cientificos
GROUP BY tipo_trecho
ORDER BY total DESC
""")
st.dataframe(df_trechos, use_container_width=True)

st.divider()

st.subheader("Auditoria de qualidade da base")

problemas = query("""
SELECT
    id,
    titulo,
    tipo,
    area,
    ano,
    CASE WHEN resumo IS NULL OR trim(resumo) = '' THEN 'sem_resumo' ELSE '' END AS resumo,
    CASE WHEN palavras_chave IS NULL OR trim(palavras_chave) = '' THEN 'sem_palavras_chave' ELSE '' END AS palavras_chave,
    CASE WHEN area IS NULL OR trim(area) = '' THEN 'sem_area' ELSE '' END AS area_flag,
    CASE WHEN texto_completo IS NULL OR length(texto_completo) < 200 THEN 'texto_nao_extraido' ELSE '' END AS texto
FROM documentos
WHERE
    resumo IS NULL OR trim(resumo) = ''
    OR palavras_chave IS NULL OR trim(palavras_chave) = ''
    OR area IS NULL OR trim(area) = ''
    OR texto_completo IS NULL OR length(texto_completo) < 200
ORDER BY id DESC
""")

st.dataframe(problemas, use_container_width=True)

st.subheader("Documentos sem trechos extraídos")

sem_trechos = query("""
SELECT d.id, d.titulo, d.tipo, d.area, d.ano
FROM documentos d
LEFT JOIN trechos_cientificos t ON t.documento_id = d.id
WHERE t.id IS NULL
ORDER BY d.id DESC
""")

st.dataframe(sem_trechos, use_container_width=True)

st.divider()

st.subheader("Últimos documentos cadastrados")
ultimos = query("""
SELECT id, titulo, tipo, area, autores, ano, criado_em
FROM documentos
ORDER BY id DESC
LIMIT 20
""")
st.dataframe(ultimos, use_container_width=True)
