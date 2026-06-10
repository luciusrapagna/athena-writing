import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st

from src.project_manager.project_manager import (
    criar_projeto,
    listar_projetos
)

from src.config.configuracao_projeto import (
    salvar_configuracao,
    carregar_configuracao
)

st.set_page_config(
    page_title='ATHENA Writing | Projeto',
    layout='wide'
)

st.title('Módulo 00 — Gerenciador de Projetos V2')

st.info('Crie ou selecione um projeto antes de iniciar a escrita científica.')

st.markdown('## Criar novo projeto')

nome = st.text_input('Nome do projeto')

if st.button('Criar projeto'):
    if nome.strip():
        pasta = criar_projeto(nome)
        st.session_state['projeto_ativo'] = pasta.name
        st.success(f'Projeto criado e selecionado: {pasta.name}')
    else:
        st.warning('Informe um nome para o projeto.')

st.markdown('---')
st.markdown('## Abrir projeto existente')

projetos = listar_projetos()

if projetos:
    projeto_escolhido = st.selectbox('Projetos disponíveis', projetos)

    if st.button('Abrir projeto'):
        st.session_state['projeto_ativo'] = projeto_escolhido
        st.success(f'Projeto ativo: {projeto_escolhido}')
else:
    st.write('Nenhum projeto encontrado.')

if 'projeto_ativo' in st.session_state:
    projeto = st.session_state['projeto_ativo']

    st.markdown('---')
    st.success(f'Projeto atualmente ativo: {projeto}')

    st.markdown('## Configuração científica do projeto')

    config_atual = carregar_configuracao(projeto)

    tipo_documento = st.selectbox(
        'Tipo de documento',
        [
            'Artigo Científico',
            'TCC',
            'Monografia',
            'Dissertação',
            'Tese',
            'Projeto de Pesquisa',
            'Projeto de Extensão',
            'Relatório Técnico'
        ],
        index=0
    )

    nivel_escrita = st.selectbox(
        'Nível de escrita',
        [
            'Graduação',
            'Especialização',
            'Mestrado',
            'Doutorado',
            'Artigo A1'
        ],
        index=0
    )

    norma = st.radio(
        'Norma de referência',
        ['ABNT', 'Vancouver'],
        horizontal=True
    )

    idioma = st.selectbox(
        'Idioma do documento',
        [
            'Português',
            'Inglês',
            'Espanhol'
        ],
        index=0
    )

    area = st.text_input(
        'Área do conhecimento',
        value=config_atual.get('area', '')
    )

    configuracao = {
        'tipo_documento': tipo_documento,
        'nivel_escrita': nivel_escrita,
        'norma': norma,
        'idioma': idioma,
        'area': area
    }

    if st.button('Salvar configuração do projeto'):
        salvar_configuracao(projeto, configuracao)
        st.session_state['configuracao_projeto'] = configuracao
        st.success('Configuração científica salva com sucesso.')

    if config_atual:
        st.markdown('### Configuração salva anteriormente')
        st.json(config_atual)
