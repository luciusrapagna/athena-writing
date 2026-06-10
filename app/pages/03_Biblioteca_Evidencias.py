import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import pandas as pd
import streamlit as st

from src.evidence.leitor_evidencias import (
    processar_pdf,
    salvar_evidencias,
    carregar_evidencias
)

st.set_page_config(
    page_title='ATHENA Writing | Biblioteca de Evidências',
    layout='wide'
)

st.title('Módulo 03 — Biblioteca de Evidências')

if 'projeto_ativo' not in st.session_state:
    st.warning('Antes de enviar artigos, crie ou abra um projeto no Módulo 00 — Projeto.')
    st.stop()

projeto = st.session_state['projeto_ativo']

st.success(f'Projeto ativo: {projeto}')

st.info('Envie artigos científicos em PDF. O ATHENA extrairá metadados básicos e criará uma biblioteca interna de evidências.')

uploaded_files = st.file_uploader(
    'Enviar artigos científicos em PDF',
    type=['pdf'],
    accept_multiple_files=True
)

evidencias_existentes = carregar_evidencias(projeto)

if uploaded_files:
    novas_evidencias = []

    for arquivo in uploaded_files:
        with st.spinner(f'Processando {arquivo.name}...'):
            evidencia = processar_pdf(projeto, arquivo)
            novas_evidencias.append(evidencia)

    evidencias = evidencias_existentes + novas_evidencias
    salvar_evidencias(projeto, evidencias)

    st.success(f'{len(novas_evidencias)} artigo(s) processado(s) e salvo(s) na biblioteca.')

else:
    evidencias = evidencias_existentes

if evidencias:
    st.markdown('## Artigos cadastrados')

    tabela = pd.DataFrame([
        {
            'Arquivo': e.get('arquivo', ''),
            'Título': e.get('titulo', ''),
            'Ano': e.get('ano', ''),
            'DOI': e.get('doi', '')
        }
        for e in evidencias
    ])

    st.dataframe(tabela, use_container_width=True)

    st.markdown('## Resumos extraídos')

    for i, e in enumerate(evidencias, start=1):
        with st.expander(f'Artigo {i}: {e.get("titulo", "Sem título")}'):
            st.write(f'**Arquivo:** {e.get("arquivo", "")}')
            st.write(f'**Ano:** {e.get("ano", "")}')
            st.write(f'**DOI:** {e.get("doi", "")}')
            st.text_area(
                'Resumo ou trecho inicial extraído',
                e.get('resumo', ''),
                height=220,
                key=f'resumo_{i}'
            )

    if st.button('Aprovar biblioteca de evidências'):
        st.session_state['evidencias_aprovadas'] = True
        st.success('Biblioteca de evidências aprovada. Próxima etapa: Discussão Científica.')
else:
    st.write('Nenhum artigo cadastrado ainda.')
