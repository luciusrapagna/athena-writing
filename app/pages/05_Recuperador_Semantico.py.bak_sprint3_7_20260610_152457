import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st

from src.discussion.recuperador import recuperar_trechos

st.set_page_config(
    page_title='ATHENA Writing | Recuperador Semântico',
    layout='wide'
)

st.title('Módulo 05 — Recuperador Semântico')

if 'projeto_ativo' not in st.session_state:
    st.warning('Antes de consultar a base científica, crie ou abra um projeto no Módulo 00 — Projeto.')
    st.stop()

projeto = st.session_state['projeto_ativo']

st.success(f'Projeto ativo: {projeto}')

st.info('Digite um resultado, tema ou pergunta científica. O ATHENA buscará os trechos mais próximos nos artigos enviados.')

consulta = st.text_area(
    'Consulta científica',
    placeholder='Exemplo: Os estudantes dos períodos finais apresentaram melhor desempenho acadêmico.'
)

top_k = st.slider(
    'Número de trechos recuperados',
    min_value=3,
    max_value=15,
    value=5
)

if st.button('Buscar trechos relevantes'):
    if not consulta.strip():
        st.warning('Digite uma consulta para buscar nos artigos.')
    else:
        with st.spinner('Buscando trechos relevantes na base científica...'):
            resultados = recuperar_trechos(projeto, consulta, top_k=top_k)

        if resultados:
            st.session_state['trechos_recuperados'] = resultados

            st.markdown('## Trechos recuperados')

            for i, r in enumerate(resultados, start=1):
                st.markdown(f'### Trecho {i}')
                st.write(f'**Artigo:** {r.get("artigo", "")}')
                st.write(f'**Chunk:** {r.get("chunk_id", "")}')
                st.write(f'**Similaridade:** {r.get("similaridade", 0):.3f}')
                st.write(r.get('texto', ''))
        else:
            st.warning('Nenhum trecho encontrado. Verifique se a Base Científica foi gerada no Módulo 04.')
