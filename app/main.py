import streamlit as st

st.set_page_config(
    page_title='ATHENA Writing',
    layout='wide'
)

st.title('ATHENA Writing')
st.subheader('Motor de escrita científica e acadêmica')

st.markdown('''
O ATHENA Writing transforma metodologia, resultados, tabelas, figuras e artigos científicos em documentos acadêmicos completos.
''')

st.markdown('## Fluxo do sistema')

st.page_link('pages/00_Projeto.py', label='0. Projeto', icon='📁')
st.page_link('pages/01_Metodologia.py', label='1. Metodologia', icon='📝')
st.page_link('pages/02_Resultados.py', label='2. Resultados', icon='📊')
st.page_link('pages/03_Biblioteca_Evidencias.py', label='3. Biblioteca de Evidências', icon='📚')
st.page_link('pages/04_Base_Cientifica.py', label='4. Base Científica', icon='🧠')
st.page_link('pages/05_Recuperador_Semantico.py', label='5. Recuperador Semântico', icon='🔎')
st.page_link('pages/06_Discussao_Cientifica.py', label='6. Discussão Científica', icon='🧾')
st.page_link('pages/07_Biblioteca_Documentos.py', label='7. Biblioteca de Documentos', icon='🗂️')
st.page_link('pages/08_Curadoria_Cientifica.py', label='8. Curadoria Científica', icon='🧪')
st.page_link('pages/09_Gerador_Metodologia.py', label='9. Gerador de Metodologia', icon='📝')
st.page_link('pages/10_Orientadora_Cientifica.py', label='10. ATHENA Orientadora', icon='🧭')
st.page_link('pages/11_Internacionalizacao.py', label='11. Internacionalização', icon='🌎')
st.page_link('pages/12_Referencias.py', label='12. Referências', icon='📑')
