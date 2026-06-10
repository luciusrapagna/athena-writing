import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import pandas as pd
import streamlit as st

from src.results.interpretador_resultados import (
    inventariar_arquivos,
    ler_tabela,
    gerar_legenda,
    descrever_tabela,
    descrever_figura
)

from src.config.configuracao_projeto import carregar_configuracao

st.set_page_config(
    page_title='ATHENA Writing | Resultados',
    layout='wide'
)

st.title('Módulo 02 — Resultados V2')

if 'projeto_ativo' not in st.session_state:
    st.warning('Antes de enviar resultados, crie ou abra um projeto no Módulo 00 — Projeto.')
    st.stop()

projeto = st.session_state['projeto_ativo']
configuracao = carregar_configuracao(projeto)

st.success(f'Projeto ativo: {projeto}')

if configuracao:
    st.markdown('### Configuração científica carregada')
    st.json(configuracao)
else:
    st.warning('Nenhuma configuração científica encontrada. Recomenda-se configurar o projeto no Módulo 00.')

st.info('Envie tabelas e figuras já prontas. O ATHENA Writing não realiza estatística nova; ele descreve academicamente os resultados apresentados.')

fonte = st.text_input(
    'Fonte padrão das tabelas e figuras',
    value='Dados da pesquisa'
)

uploaded_files = st.file_uploader(
    'Envie tabelas, figuras ou documentos de resultados',
    type=['xlsx', 'csv', 'png', 'jpg', 'jpeg', 'svg', 'docx'],
    accept_multiple_files=True
)

if uploaded_files:
    inventario = inventariar_arquivos(uploaded_files)

    st.markdown('## Inventário de tabelas e figuras')

    inventario_df = pd.DataFrame(inventario)
    st.dataframe(inventario_df, use_container_width=True)

    textos_resultados = []

    st.markdown('---')
    st.markdown('## Pré-visualização e descrição dos resultados')

    for item, arquivo in zip(inventario, uploaded_files):
        tipo = item['tipo']
        numero = item['numero']
        nome = item['nome_arquivo']

        st.markdown(f'### {tipo} {numero} — {nome}')

        if tipo == 'Tabela':
            df = ler_tabela(arquivo)

            if df is not None:
                st.dataframe(df, use_container_width=True)

                legenda = gerar_legenda(tipo, numero, nome, fonte)
                descricao = descrever_tabela(df, numero, configuracao)

                st.markdown('**Legenda sugerida:**')
                st.write(legenda)

                st.markdown('**Descrição automática:**')
                st.write(descricao)

                textos_resultados.append(legenda + '\n' + descricao)

        elif tipo == 'Figura':
            if item['extensao'] != '.svg':
                st.image(arquivo, caption=f'Figura {numero}. {nome}. Fonte: {fonte}.')

            legenda = gerar_legenda(tipo, numero, nome, fonte)
            descricao = descrever_figura(numero, nome, configuracao)

            st.markdown('**Legenda sugerida:**')
            st.write(legenda)

            st.markdown('**Descrição automática:**')
            st.write(descricao)

            textos_resultados.append(legenda + '\n' + descricao)

    st.session_state['resultados_texto'] = '\n\n'.join(textos_resultados)

    st.markdown('---')
    st.markdown('## Seção RESULTADOS gerada')

    st.text_area(
        'Texto consolidado dos Resultados',
        st.session_state['resultados_texto'],
        height=500
    )

    if st.button('Aprovar resultados'):
        st.session_state['resultados_aprovados'] = True
        st.success('Resultados aprovados. Próxima etapa: Biblioteca de Evidências.')
