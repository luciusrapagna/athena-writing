import json
import re
import shutil
from pathlib import Path

import fitz


BASE_DIR = Path('data/projects')


def limpar_nome_arquivo(nome):
    nome = re.sub(r'[^a-zA-Z0-9_\-.]', '_', nome)
    return nome


def extrair_texto_pdf(caminho_pdf, limite_paginas=3):
    texto = ''

    with fitz.open(caminho_pdf) as doc:
        total = min(len(doc), limite_paginas)

        for i in range(total):
            texto += doc[i].get_text() + '\n'

    return texto.strip()


def extrair_doi(texto):
    padrao = r'10\.\d{4,9}/[-._;()/:A-Z0-9]+'
    encontrados = re.findall(padrao, texto, flags=re.IGNORECASE)

    if encontrados:
        return encontrados[0].rstrip('.')

    return ''


def tentar_identificar_ano(texto):
    anos = re.findall(r'\b(19[8-9][0-9]|20[0-9]{2})\b', texto)

    if anos:
        return anos[0]

    return ''


def tentar_identificar_titulo(texto):
    linhas = [l.strip() for l in texto.splitlines() if len(l.strip()) > 10]

    if not linhas:
        return 'Título não identificado'

    for linha in linhas[:10]:
        if len(linha) > 20 and len(linha) < 220:
            return linha

    return linhas[0]


def extrair_resumo(texto):
    texto_lower = texto.lower()

    marcadores = ['abstract', 'resumo']

    for marcador in marcadores:
        pos = texto_lower.find(marcador)

        if pos != -1:
            trecho = texto[pos:pos + 1800]
            return trecho.strip()

    return texto[:1200].strip()


def salvar_artigo_no_projeto(nome_projeto, uploaded_file):
    nome_projeto = nome_projeto.strip().replace(' ', '_')

    pasta_artigos = BASE_DIR / nome_projeto / 'artigos'
    pasta_artigos.mkdir(parents=True, exist_ok=True)

    nome_seguro = limpar_nome_arquivo(uploaded_file.name)
    caminho_destino = pasta_artigos / nome_seguro

    with open(caminho_destino, 'wb') as f:
        f.write(uploaded_file.getbuffer())

    return caminho_destino


def processar_pdf(nome_projeto, uploaded_file):
    caminho_pdf = salvar_artigo_no_projeto(nome_projeto, uploaded_file)

    texto = extrair_texto_pdf(caminho_pdf)

    evidencia = {
        'arquivo': caminho_pdf.name,
        'titulo': tentar_identificar_titulo(texto),
        'ano': tentar_identificar_ano(texto),
        'doi': extrair_doi(texto),
        'resumo': extrair_resumo(texto),
        'texto_inicial': texto[:3000]
    }

    return evidencia


def salvar_evidencias(nome_projeto, evidencias):
    nome_projeto = nome_projeto.strip().replace(' ', '_')

    pasta = BASE_DIR / nome_projeto
    pasta.mkdir(parents=True, exist_ok=True)

    caminho = pasta / 'evidencias.json'

    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(evidencias, f, ensure_ascii=False, indent=4)

    return caminho


def carregar_evidencias(nome_projeto):
    nome_projeto = nome_projeto.strip().replace(' ', '_')

    caminho = BASE_DIR / nome_projeto / 'evidencias.json'

    if not caminho.exists():
        return []

    with open(caminho, 'r', encoding='utf-8') as f:
        return json.load(f)
