def gerar_metodologia(dados):
    titulo = dados.get('titulo', '')
    local = dados.get('local', '')
    instituicao = dados.get('instituicao', '')
    delineamento = dados.get('delineamento', '')
    periodo = dados.get('periodo', '')
    participantes = dados.get('participantes', '')
    inclusao = dados.get('inclusao', '')
    exclusao = dados.get('exclusao', '')
    instrumentos = dados.get('instrumentos', '')
    softwares = dados.get('softwares', '')
    procedimentos = dados.get('procedimentos', '')
    cep = dados.get('cep', '')

    texto = f'''
2. METODOLOGIA

Trata-se de um estudo {delineamento}, desenvolvido no(a) {local}, vinculado(a) ao(à) {instituicao}.

A coleta de dados foi realizada no período de {periodo}. A população/amostra do estudo foi composta por {participantes}.

Foram considerados como critérios de inclusão: {inclusao}. Como critérios de exclusão, foram adotados: {exclusao}.

Para a coleta de dados, foram utilizados os seguintes instrumentos, materiais ou recursos: {instrumentos}.

Os procedimentos metodológicos consistiram em {procedimentos}.

Os dados foram organizados e sistematizados com apoio dos seguintes softwares ou ferramentas: {softwares}.

{cep}

A metodologia foi estruturada de forma a garantir coerência entre os objetivos do estudo, os procedimentos empregados e os resultados apresentados.
'''
    return texto.strip()
