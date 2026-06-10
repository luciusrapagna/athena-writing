import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st

from src.internationalization.internacionalizacao import (
    gerar_abstract_ingles,
    gerar_highlights,
    gerar_carta_editor,
    gerar_versao_ingles_cientifico
)

BASE_DIR = Path('data/projects')

st.set_page_config(
    page_title='ATHENA Writing | Internacionalização',
    layout='wide'
)

st.title('Módulo 11 — Internacionalização Científica')

if 'projeto_ativo' not in st.session_state:
    st.warning('Antes de internacionalizar o manuscrito, crie ou abra um projeto no Módulo 00 — Projeto.')
    st.stop()

projeto = st.session_state['projeto_ativo']
pasta = BASE_DIR / projeto
pasta.mkdir(parents=True, exist_ok=True)

st.success(f'Projeto ativo: {projeto}')

st.info('Este módulo gera materiais iniciais para submissão internacional: Abstract, Highlights, versão em inglês científico e carta ao editor.')

titulo = st.text_input('Título do manuscrito')
revista = st.text_input('Revista-alvo, opcional')

objetivo = st.text_area('Objective / Objetivo do estudo', height=120)
metodologia = st.text_area('Methods / Síntese da metodologia', height=140)
resultados = st.text_area('Results / Síntese dos resultados', height=160)
conclusao = st.text_area('Conclusion / Síntese da conclusão', height=140)

texto_portugues = st.text_area(
    'Cole aqui uma seção em português para preparar versão em inglês científico',
    height=260
)

if st.button('Gerar pacote internacional'):
    abstract = gerar_abstract_ingles(
        titulo=titulo,
        objetivo=objetivo,
        metodologia=metodologia,
        resultados=resultados,
        conclusao=conclusao
    )

    highlights = gerar_highlights(
        resultados=resultados,
        conclusao=conclusao
    )

    carta = gerar_carta_editor(
        titulo=titulo,
        revista=revista
    )

    versao_ingles = gerar_versao_ingles_cientifico(texto_portugues)

    st.session_state['abstract_ingles'] = abstract
    st.session_state['highlights'] = highlights
    st.session_state['carta_editor'] = carta
    st.session_state['versao_ingles'] = versao_ingles

    (pasta / 'abstract_ingles.txt').write_text(abstract, encoding='utf-8')
    (pasta / 'highlights.txt').write_text(highlights, encoding='utf-8')
    (pasta / 'carta_editor.txt').write_text(carta, encoding='utf-8')
    (pasta / 'versao_ingles_cientifico.txt').write_text(versao_ingles, encoding='utf-8')

    st.success('Pacote internacional gerado e salvo no projeto.')

if 'abstract_ingles' in st.session_state:
    st.markdown('## Abstract')
    st.text_area('Abstract em inglês', st.session_state['abstract_ingles'], height=300)

    st.markdown('## Highlights')
    st.text_area('Highlights', st.session_state['highlights'], height=220)

    st.markdown('## Carta ao editor')
    st.text_area('Cover letter', st.session_state['carta_editor'], height=320)

    st.markdown('## Versão em inglês científico')
    st.text_area('Scientific English version', st.session_state['versao_ingles'], height=360)
