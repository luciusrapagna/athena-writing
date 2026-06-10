import streamlit as st
import sqlite3
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DB = BASE / "db" / "athena_writing.db"

st.set_page_config(page_title="Gerador de Metodologia", layout="wide")

st.title("📝 Gerador de Metodologia")
st.markdown("Gere uma seção metodológica acadêmica a partir de um formulário estruturado e dos padrões do banco ATHENA Writing.")

def buscar_padroes(categoria="metodologia"):
    con = sqlite3.connect(DB)
    cur = con.cursor()
    rows = cur.execute("""
        SELECT titulo, padrao
        FROM padroes_escrita
        WHERE categoria = ? AND ativo = 1
        ORDER BY id
    """, (categoria,)).fetchall()
    con.close()
    return rows

def salvar_producao(texto):
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("""
        INSERT INTO producoes (projeto_id, tipo_texto, texto, versao)
        VALUES (NULL, 'metodologia', ?, 1)
    """, (texto,))
    con.commit()
    con.close()

def gerar_metodologia(dados, padroes):
    partes = []

    tipo = dados["tipo_estudo"].strip()
    abordagem = dados["abordagem"].strip()
    local = dados["local"].strip()
    populacao = dados["populacao"].strip()
    amostra = dados["amostra"].strip()
    criterios_inclusao = dados["criterios_inclusao"].strip()
    criterios_exclusao = dados["criterios_exclusao"].strip()
    variaveis = dados["variaveis"].strip()
    coleta = dados["coleta"].strip()
    analise = dados["analise"].strip()
    cep = dados["cep"].strip()

    if tipo:
        partes.append(f"Trata-se de um estudo {tipo}, com abordagem {abordagem or 'quantitativa'}, desenvolvido com o objetivo de responder à pergunta de pesquisa proposta.")

    if local:
        partes.append(f"O estudo será realizado em {local}, considerando o contexto institucional e populacional relacionado ao tema investigado.")

    if populacao:
        partes.append(f"A população do estudo será composta por {populacao}.")

    if amostra:
        partes.append(f"A amostra será constituída por {amostra}, conforme os critérios definidos para a seleção dos participantes ou documentos analisados.")

    if criterios_inclusao:
        partes.append(f"Serão incluídos {criterios_inclusao}.")

    if criterios_exclusao:
        partes.append(f"Serão excluídos {criterios_exclusao}.")

    if variaveis:
        partes.append(f"As principais variáveis analisadas serão: {variaveis}.")

    if coleta:
        partes.append(f"A coleta de dados será realizada por meio de {coleta}.")

    if analise:
        partes.append(f"Os dados serão analisados por meio de {analise}.")

    if cep:
        partes.append(f"Quanto aos aspectos éticos, {cep}.")

    if padroes:
        partes.append("A construção metodológica foi orientada por padrões de escrita científica armazenados na base ATHENA Writing.")

    return "\n\n".join(partes)

with st.form("form_metodologia"):
    col1, col2 = st.columns(2)

    with col1:
        tipo_estudo = st.selectbox(
            "Tipo de estudo",
            [
                "observacional, transversal e descritivo",
                "observacional, transversal e analítico",
                "descritivo, com abordagem quantitativa",
                "qualitativo, exploratório e descritivo",
                "revisão integrativa da literatura",
                "revisão sistemática da literatura",
                "relato de experiência",
                "estudo documental",
                "outro"
            ]
        )
        abordagem = st.selectbox("Abordagem", ["quantitativa", "qualitativa", "quanti-qualitativa", "mista"])
        local = st.text_input("Local/contexto do estudo")

    with col2:
        populacao = st.text_input("População")
        amostra = st.text_input("Amostra")
        variaveis = st.text_area("Variáveis principais", height=100)

    criterios_inclusao = st.text_area("Critérios de inclusão", height=90)
    criterios_exclusao = st.text_area("Critérios de exclusão", height=90)
    coleta = st.text_area("Instrumentos/procedimentos de coleta", height=100)
    analise = st.text_area("Análise dos dados", height=100)
    cep = st.text_area("Aspectos éticos / CEP", height=90)

    gerar = st.form_submit_button("Gerar metodologia")

if gerar:
    dados = {
        "tipo_estudo": tipo_estudo,
        "abordagem": abordagem,
        "local": local,
        "populacao": populacao,
        "amostra": amostra,
        "variaveis": variaveis,
        "criterios_inclusao": criterios_inclusao,
        "criterios_exclusao": criterios_exclusao,
        "coleta": coleta,
        "analise": analise,
        "cep": cep,
    }

    padroes = buscar_padroes("metodologia")
    texto = gerar_metodologia(dados, padroes)
    salvar_producao(texto)

    st.success("Metodologia gerada e salva no banco ATHENA Writing.")
    st.subheader("Texto gerado")
    st.text_area("Metodologia", texto, height=420)

    st.download_button(
        "Baixar metodologia em TXT",
        data=texto,
        file_name="metodologia_athena_writing.txt",
        mime="text/plain"
    )

st.divider()
st.subheader("Padrões de metodologia disponíveis no banco")

padroes = buscar_padroes("metodologia")
if padroes:
    for titulo, padrao in padroes:
        with st.expander(titulo):
            st.write(padrao)
else:
    st.info("Nenhum padrão de metodologia cadastrado.")
