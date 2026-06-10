import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st

from src.evidence.leitor_evidencias import carregar_evidencias
from src.references.gerador_referencias import gerar_todas_referencias

BASE_DIR = Path('data/projects')

st.set_page_config(
    page_title='ATHENA Writing | Referências',
    layout='wide'
)

st.title('Módulo 12 — Referências Inteligentes')

if 'projeto_ativo' not in st.session_state:
    st.warning('Antes de gerar referências, crie ou abra um projeto no Módulo 00 — Projeto.')
    st.stop()

projeto = st.session_state['projeto_ativo']
pasta = BASE_DIR / projeto
pasta.mkdir(parents=True, exist_ok=True)

st.success(f'Projeto ativo: {projeto}')

evidencias = carregar_evidencias(projeto)

if not evidencias:
    st.warning('Nenhuma evidência encontrada. Envie artigos no Módulo 03 — Biblioteca de Evidências.')
    st.stop()

st.info('Este módulo gera referências em ABNT, Vancouver, RIS e BibTeX a partir dos artigos cadastrados.')

st.write(f'Total de artigos encontrados: {len(evidencias)}')

if st.button('Gerar referências'):
    refs = gerar_todas_referencias(evidencias)

    st.session_state['referencias_geradas'] = refs

    (pasta / 'referencias_abnt.txt').write_text(refs['abnt'], encoding='utf-8')
    (pasta / 'referencias_vancouver.txt').write_text(refs['vancouver'], encoding='utf-8')
    (pasta / 'referencias.ris').write_text(refs['ris'], encoding='utf-8')
    (pasta / 'referencias.bib').write_text(refs['bibtex'], encoding='utf-8')

    st.success('Referências geradas e salvas no projeto.')

if 'referencias_geradas' in st.session_state:
    refs = st.session_state['referencias_geradas']

    st.markdown('## ABNT')
    st.text_area('Referências ABNT', refs['abnt'], height=260)

    st.markdown('## Vancouver')
    st.text_area('Referências Vancouver', refs['vancouver'], height=260)

    st.markdown('## RIS para Zotero')
    st.text_area('Arquivo RIS', refs['ris'], height=260)

    st.markdown('## BibTeX')
    st.text_area('Arquivo BibTeX', refs['bibtex'], height=260)
