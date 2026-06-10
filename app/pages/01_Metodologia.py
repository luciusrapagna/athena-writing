import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st

from src.methodology.gerador_metodologia import gerar_metodologia
from src.config.configuracao_projeto import carregar_configuracao

st.set_page_config(
    page_title='ATHENA Writing | Metodologia',
    layout='wide'
)

st.title('Módulo 01 — Assistente Metodológico V2')

if 'projeto_ativo' not in st.session_state:
    st.warning('Antes de escrever a metodologia, crie ou abra um projeto no Módulo 00 — Projeto.')
    st.stop()

projeto = st.session_state['projeto_ativo']
configuracao = carregar_configuracao(projeto)

st.success(f'Projeto ativo: {projeto}')

if configuracao:
    st.markdown('### Configuração científica carregada')
    st.json(configuracao)
else:
    st.warning('Nenhuma configuração científica encontrada. Recomenda-se configurar o projeto no Módulo 00.')

st.info('Descreva sua pesquisa por formulário. Futuramente, este módulo também aceitará áudio para transcrição automática.')

col1, col2 = st.columns(2)

with col1:
    titulo = st.text_input('Título provisório do trabalho')
    instituicao = st.text_input('Instituição')
    local = st.text_input('Local da pesquisa')

with col2:
    delineamento = st.selectbox(
        'Delineamento do estudo',
        [
            'observacional de abordagem quantitativa',
            'observacional de abordagem qualitativa',
            'observacional de abordagem mista',
            'experimental',
            'descritivo',
            'exploratório',
            'transversal',
            'longitudinal',
            'relato de experiência',
            'relato de caso'
        ]
    )

    periodo = st.text_input('Período de coleta de dados')
    participantes = st.text_area('População/amostra/participantes')

st.markdown('---')

inclusao = st.text_area('Critérios de inclusão')
exclusao = st.text_area('Critérios de exclusão')
instrumentos = st.text_area('Materiais, instrumentos, questionários, equipamentos ou recursos utilizados')
softwares = st.text_area('Softwares ou ferramentas utilizadas')
procedimentos = st.text_area('Descreva livremente como a pesquisa foi realizada')

cep_opcao = st.radio(
    'O estudo envolve seres humanos?',
    ['Não', 'Sim'],
    horizontal=True
)

cep = ''

if cep_opcao == 'Sim':
    cep_numero = st.text_input('Número do parecer CEP, se houver')
    if cep_numero:
        cep = f'O estudo foi submetido e aprovado por Comitê de Ética em Pesquisa, sob parecer número {cep_numero}.'
    else:
        cep = 'Por envolver seres humanos, o estudo deverá observar as normas éticas vigentes e ser submetido à apreciação de Comitê de Ética em Pesquisa, quando aplicável.'

audio = st.file_uploader(
    'Opcional: envie um áudio descrevendo a metodologia',
    type=['mp3', 'wav', 'm4a']
)

if audio:
    st.warning('Áudio recebido. A transcrição automática será implementada em etapa posterior.')

dados = {
    'titulo': titulo,
    'instituicao': instituicao,
    'local': local,
    'delineamento': delineamento,
    'periodo': periodo,
    'participantes': participantes,
    'inclusao': inclusao,
    'exclusao': exclusao,
    'instrumentos': instrumentos,
    'softwares': softwares,
    'procedimentos': procedimentos,
    'cep': cep
}

if st.button('Gerar metodologia científica'):
    metodologia = gerar_metodologia(dados, configuracao)

    st.session_state['metodologia'] = metodologia

    st.markdown('## Metodologia gerada')
    st.text_area(
        'Texto gerado',
        metodologia,
        height=460
    )

    st.success('Metodologia gerada com sucesso. Revise, edite e aprove antes de seguir.')

if 'metodologia' in st.session_state:
    if st.button('Aprovar metodologia'):
        st.session_state['metodologia_aprovada'] = True
        st.success('Metodologia aprovada. Próxima etapa: Resultados.')
