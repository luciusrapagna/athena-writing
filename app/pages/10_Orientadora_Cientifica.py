import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import json
import streamlit as st

from src.advisor.orientadora import gerar_relatorio_orientadora
from src.evidence.leitor_evidencias import carregar_evidencias

BASE_DIR = Path('data/projects')

st.set_page_config(
    page_title='ATHENA Writing | Orientadora',
    layout='wide'
)

st.title('Módulo 10 — ATHENA Orientadora Científica')

if 'projeto_ativo' not in st.session_state:
    st.warning('Antes de usar a orientadora, crie ou abra um projeto no Módulo 00 — Projeto.')
    st.stop()

projeto = st.session_state['projeto_ativo']
pasta = BASE_DIR / projeto

st.success(f'Projeto ativo: {projeto}')

st.info('Este módulo simula uma orientação científica crítica, avaliando robustez, fragilidades, publicabilidade e próximos ajustes do manuscrito.')

evidencias = carregar_evidencias(projeto)
qtd_artigos_detectados = len(evidencias)

st.markdown('## Avaliação orientadora')

col1, col2 = st.columns(2)

with col1:
    objetivo_respondido = st.radio(
        'O objetivo principal foi respondido?',
        ['Sim', 'Parcialmente', 'Não'],
        horizontal=True
    )

    hipotese_confirmada = st.radio(
        'A hipótese inicial foi confirmada?',
        ['Sim', 'Parcialmente', 'Não', 'Não se aplica'],
        horizontal=True
    )

    conclusoes_sustentadas = st.radio(
        'As conclusões são sustentadas pelos resultados?',
        ['Sim', 'Parcialmente', 'Não'],
        horizontal=True
    )

with col2:
    qtd_artigos = st.number_input(
        'Número de artigos usados na discussão',
        min_value=0,
        value=qtd_artigos_detectados,
        step=1
    )

    possui_limitacoes = st.checkbox('O texto possui limitações metodológicas explícitas?')
    possui_lacunas = st.checkbox('O texto apresenta lacunas do conhecimento?')
    possui_internacional = st.checkbox('A discussão inclui literatura internacional?')

dados = {
    'qtd_artigos': int(qtd_artigos),
    'objetivo_respondido': objetivo_respondido,
    'hipotese_confirmada': hipotese_confirmada,
    'conclusoes_sustentadas': conclusoes_sustentadas,
    'possui_limitacoes': possui_limitacoes,
    'possui_lacunas': possui_lacunas,
    'possui_internacional': possui_internacional
}

if st.button('Gerar parecer da ATHENA Orientadora'):
    relatorio, score, publicabilidade, fragilidades, recomendacoes = gerar_relatorio_orientadora(dados)

    st.session_state['relatorio_orientadora'] = relatorio

    pasta.mkdir(parents=True, exist_ok=True)

    (pasta / 'relatorio_orientadora.txt').write_text(relatorio, encoding='utf-8')

    with open(pasta / 'relatorio_orientadora.json', 'w', encoding='utf-8') as f:
        json.dump(
            {
                'score': score,
                'publicabilidade': publicabilidade,
                'fragilidades': fragilidades,
                'recomendacoes': recomendacoes,
                'dados': dados
            },
            f,
            ensure_ascii=False,
            indent=4
        )

    st.success('Parecer da ATHENA Orientadora gerado e salvo no projeto.')

if 'relatorio_orientadora' in st.session_state:
    st.markdown('## Parecer gerado')

    st.text_area(
        'Relatório da orientadora',
        st.session_state['relatorio_orientadora'],
        height=620
    )
