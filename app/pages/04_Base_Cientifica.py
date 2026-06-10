import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import pandas as pd
import streamlit as st

from src.discussion.chunker import (
    criar_chunks_do_projeto,
    carregar_chunks
)

st.set_page_config(
    page_title='ATHENA Writing | Base Científica',
    layout='wide'
)

st.title('Módulo 04 — Base Científica de Trechos')

if 'projeto_ativo' not in st.session_state:
    st.warning('Antes de gerar a base científica, crie ou abra um projeto no Módulo 00 — Projeto.')
    st.stop()

projeto = st.session_state['projeto_ativo']

st.success(f'Projeto ativo: {projeto}')

st.info('Este módulo transforma os artigos PDF carregados em trechos científicos organizados. Esses trechos serão usados para escrever a Discussão, as Lacunas e a Introdução.')

if st.button('Gerar base de trechos científicos'):
    with st.spinner('Extraindo texto completo dos artigos e criando chunks...'):
        chunks = criar_chunks_do_projeto(projeto)

    if chunks:
        st.success(f'Base criada com {len(chunks)} trechos científicos.')
    else:
        st.warning('Nenhum PDF encontrado na pasta de artigos do projeto.')

chunks = carregar_chunks(projeto)

if chunks:
    st.markdown('## Trechos científicos disponíveis')

    tabela = pd.DataFrame([
        {
            'Artigo': c.get('artigo', ''),
            'Chunk': c.get('chunk_id', ''),
            'Prévia': c.get('texto', '')[:250]
        }
        for c in chunks
    ])

    st.dataframe(tabela, use_container_width=True)

    st.markdown('## Visualizar trechos')

    for i, chunk in enumerate(chunks[:20], start=1):
        with st.expander(f'Trecho {i} — {chunk.get("artigo", "")}'):
            st.write(chunk.get('texto', ''))

    if len(chunks) > 20:
        st.info('Exibindo apenas os 20 primeiros trechos para não sobrecarregar a tela.')
else:
    st.write('Nenhuma base de trechos criada ainda.')
