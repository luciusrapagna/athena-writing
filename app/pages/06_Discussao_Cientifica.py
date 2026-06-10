import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st

from src.config.configuracao_projeto import carregar_configuracao
from app.core.discussao_adapter import recuperar_trechos_para_discussao
from src.discussion.gerador_discussao import gerar_discussao

BASE_DIR = Path('data/projects')

st.set_page_config(
    page_title='ATHENA Writing | Discussão Científica',
    layout='wide'
)

st.title('Módulo 06 — Discussão Científica V2')

if 'projeto_ativo' not in st.session_state:
    st.warning('Antes de gerar a discussão, crie ou abra um projeto no Módulo 00 — Projeto.')
    st.stop()

projeto = st.session_state['projeto_ativo']
configuracao = carregar_configuracao(projeto)

st.success(f'Projeto ativo: {projeto}')

if configuracao:
    st.markdown('### Configuração científica carregada')
    st.json(configuracao)

st.info('Este módulo utiliza os resultados do estudo e os trechos científicos recuperados dos artigos para gerar uma discussão estruturada.')

resultados_padrao = st.session_state.get('resultados_texto', '')

resultados_texto = st.text_area(
    'Cole ou revise aqui o texto dos Resultados',
    value=resultados_padrao,
    height=260
)

consulta = st.text_area(
    'Consulta para buscar evidências nos artigos',
    value=resultados_texto[:1200] if resultados_texto else '',
    height=180
)

top_k = st.slider(
    'Número de trechos científicos para usar na discussão',
    min_value=3,
    max_value=10,
    value=5
)

estilo_citacao = st.selectbox(
    'Estilo de citação',
    ['ABNT', 'Vancouver'],
    index=0
)

if st.button('Buscar evidências e gerar discussão'):
    if not consulta.strip():
        st.warning('Informe uma consulta ou cole os resultados para buscar evidências.')
    else:
        with st.spinner('Buscando trechos relevantes na base científica...'):
            trechos = recuperar_trechos_para_discussao(consulta, top_k=top_k)

        st.session_state['trechos_para_discussao'] = trechos

        with st.spinner('Gerando discussão científica...'):
            discussao = gerar_discussao(
                resultados_texto=resultados_texto,
                trechos_recuperados=trechos,
                configuracao=configuracao,
                estilo_citacao=estilo_citacao
            )

        st.session_state['discussao_texto'] = discussao

        pasta = BASE_DIR / projeto
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / 'discussao.txt').write_text(discussao, encoding='utf-8')

        st.success('Discussão científica gerada e salva no projeto.')

if 'trechos_para_discussao' in st.session_state:
    st.markdown('## Trechos científicos utilizados')

    for i, t in enumerate(st.session_state['trechos_para_discussao'], start=1):
        with st.expander(f'Trecho {i} — {t.get("artigo", "")}'):
            st.write(t.get('texto', ''))

if 'discussao_texto' in st.session_state:
    st.markdown('## Discussão gerada')

    st.text_area(
        'Texto da Discussão',
        st.session_state['discussao_texto'],
        height=700
    )

    if st.button('Aprovar discussão'):
        st.session_state['discussao_aprovada'] = True
        st.success('Discussão aprovada. Próxima etapa: Síntese Científica e Considerações Finais.')
