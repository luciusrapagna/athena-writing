import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
import pandas as pd

from app.core.recuperador_semantico import (
    indexar_trechos,
    buscar_semantico,
    estatisticas_embeddings,
)

st.set_page_config(page_title="Recuperador Semântico", layout="wide")

st.title("🔎 Recuperador Semântico")
st.caption("Busca inteligente por significado na Biblioteca Científica do ATHENA Writing.")

stats = estatisticas_embeddings()

col1, col2, col3 = st.columns(3)
col1.metric("Trechos científicos", stats["total_trechos"])
col2.metric("Trechos indexados", stats["total_embeddings"])
col3.metric("Pendentes", stats["pendentes"])

st.divider()

with st.expander("⚙️ Indexação semântica", expanded=stats["pendentes"] > 0):
    st.write(
        "A indexação cria embeddings dos trechos científicos já extraídos na Curadoria Científica. "
        "Esse processo permite recuperar evidências por similaridade de significado."
    )

    if st.button("🚀 Indexar trechos pendentes"):
        with st.spinner("Gerando embeddings dos trechos científicos..."):
            n = indexar_trechos()
        if n:
            st.success(f"{n} trechos indexados com sucesso.")
            st.rerun()
        else:
            st.info("Nenhum trecho pendente para indexar.")

st.subheader("Pesquisar evidências científicas")

consulta = st.text_area(
    "Digite uma pergunta, tema ou hipótese de pesquisa",
    placeholder="Ex.: Qual a relação entre microplásticos e alterações na microbiota intestinal humana?",
    height=120
)

top_k = st.slider("Número de trechos recuperados", 3, 20, 10)

if st.button("🔍 Buscar semanticamente"):
    if not consulta.strip():
        st.warning("Digite uma consulta para realizar a busca.")
    else:
        with st.spinner("Buscando trechos semanticamente relacionados..."):
            resultados = buscar_semantico(consulta, top_k=top_k)

        if not resultados:
            st.warning(
                "Nenhum resultado encontrado. Verifique se existem trechos científicos extraídos "
                "e se a indexação semântica já foi executada."
            )
        else:
            st.success(f"{len(resultados)} trechos recuperados.")

            tabela = []
            for r in resultados:
                tabela.append({
                    "Score": round(r.get("score", 0), 3),
                    "Documento": r.get("documento_titulo") or "",
                    "Ano": r.get("ano") or "",
                    "Tipo": r.get("tipo_trecho") or "",
                    "Área": r.get("area") or "",
                    "Trecho": (r.get("conteudo") or "")[:300]
                })

            st.dataframe(pd.DataFrame(tabela), use_container_width=True)

            st.divider()

            for i, r in enumerate(resultados, start=1):
                score = round(r.get("score", 0), 3)
                titulo_doc = r.get("documento_titulo") or "Documento não informado"
                ano = r.get("ano") or "s/d"
                tipo = r.get("tipo_trecho") or "trecho"

                with st.expander(f"{i}. {titulo_doc} ({ano}) — score {score}"):
                    st.markdown(f"**Tipo de trecho:** {tipo}")
                    st.markdown(f"**Área:** {r.get('area') or 'Não informada'}")
                    st.markdown(f"**Autores:** {r.get('autores') or 'Não informados'}")
                    st.markdown("**Conteúdo recuperado:**")
                    st.write(r.get("conteudo") or "")

                    if r.get("palavras_chave"):
                        st.markdown(f"**Palavras-chave:** {r.get('palavras_chave')}")
