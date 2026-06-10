import pandas as pd
from pathlib import Path


def inventariar_arquivos(uploaded_files):
    inventario = []
    tabela_n = 1
    figura_n = 1

    for file in uploaded_files:
        nome = file.name
        ext = Path(nome).suffix.lower()

        if ext in ['.xlsx', '.csv']:
            tipo = 'Tabela'
            numero = tabela_n
            tabela_n += 1
        elif ext in ['.png', '.jpg', '.jpeg', '.svg']:
            tipo = 'Figura'
            numero = figura_n
            figura_n += 1
        elif ext == '.docx':
            tipo = 'Documento'
            numero = len(inventario) + 1
        else:
            tipo = 'Arquivo'
            numero = len(inventario) + 1

        inventario.append({
            'tipo': tipo,
            'numero': numero,
            'nome_arquivo': nome,
            'extensao': ext
        })

    return inventario


def ler_tabela(uploaded_file):
    ext = Path(uploaded_file.name).suffix.lower()

    if ext == '.csv':
        return pd.read_csv(uploaded_file)

    if ext == '.xlsx':
        return pd.read_excel(uploaded_file)

    return None


def gerar_legenda(tipo, numero, nome_arquivo, fonte='Dados da pesquisa'):
    return f'{tipo} {numero}. Resultados apresentados no arquivo {nome_arquivo}. Fonte: {fonte}.'


def descrever_tabela(df, numero, configuracao=None):
    configuracao = configuracao or {}

    nivel = configuracao.get('nivel_escrita', 'Graduação')
    area = configuracao.get('area', '')
    idioma = configuracao.get('idioma', 'Português')

    colunas = list(df.columns)
    linhas = len(df)

    colunas_numericas = df.select_dtypes(include='number').columns.tolist()
    colunas_categoricas = df.select_dtypes(exclude='number').columns.tolist()

    texto = f'Conforme apresentado na Tabela {numero}, o conjunto de dados contempla {linhas} registros distribuídos em {len(colunas)} variáveis. '

    if area:
        texto += f'No contexto da área de {area}, esses dados permitem uma descrição inicial dos principais padrões observados. '

    if colunas_categoricas:
        texto += f'As variáveis categóricas ou textuais incluem: {", ".join(map(str, colunas_categoricas[:5]))}. '

    if colunas_numericas:
        texto += 'As variáveis numéricas demonstram variações descritivas relevantes entre os registros avaliados. '

        for col in colunas_numericas[:4]:
            maior = df[col].max()
            menor = df[col].min()
            texto += f'Na variável {col}, os valores variaram entre {menor} e {maior}. '

    else:
        texto += 'As informações apresentadas são predominantemente categóricas ou descritivas, contribuindo para a caracterização dos elementos avaliados. '

    if nivel in ['Mestrado', 'Doutorado', 'Artigo A1']:
        texto += f'A Tabela {numero} contribui para a organização analítica dos achados, permitindo identificar padrões que serão aprofundados posteriormente na discussão científica. '
    else:
        texto += f'Dessa forma, a Tabela {numero} auxilia na compreensão geral dos resultados do estudo. '

    if idioma == 'Inglês':
        texto = f'Table {numero} presents {linhas} records distributed across {len(colunas)} variables. The data provide an initial descriptive overview of the observed results.'
    elif idioma == 'Espanhol':
        texto = f'La Tabla {numero} presenta {linhas} registros distribuidos en {len(colunas)} variables, permitiendo una descripción inicial de los resultados observados.'

    return texto


def descrever_figura(numero, nome_arquivo, configuracao=None):
    configuracao = configuracao or {}

    nivel = configuracao.get('nivel_escrita', 'Graduação')
    area = configuracao.get('area', '')
    idioma = configuracao.get('idioma', 'Português')

    texto = f'Conforme ilustrado na Figura {numero}, a representação gráfica apresentada no arquivo {nome_arquivo} sintetiza visualmente parte dos resultados do estudo. '

    if area:
        texto += f'No contexto da área de {area}, a figura contribui para a visualização dos padrões observados. '

    if nivel in ['Mestrado', 'Doutorado', 'Artigo A1']:
        texto += 'A análise visual permite reconhecer tendências, contrastes ou agrupamentos que deverão ser interpretados de forma integrada às demais evidências apresentadas. '
    else:
        texto += 'A figura facilita a compreensão dos dados e apoia a descrição dos principais resultados. '

    if idioma == 'Inglês':
        texto = f'Figure {numero} provides a visual synthesis of the study results and supports the descriptive interpretation of the observed patterns.'
    elif idioma == 'Espanhol':
        texto = f'La Figura {numero} presenta una síntesis visual de los resultados del estudio y contribuye a la interpretación descriptiva de los patrones observados.'

    return texto
