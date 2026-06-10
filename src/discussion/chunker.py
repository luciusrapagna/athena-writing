import json
from pathlib import Path

import fitz


BASE_DIR = Path('data/projects')


def extrair_texto_completo_pdf(caminho_pdf):
    texto = ''

    with fitz.open(caminho_pdf) as doc:
        for pagina in doc:
            texto += pagina.get_text() + '\n'

    return texto.strip()


def dividir_em_chunks(texto, tamanho=1200, sobreposicao=150):
    chunks = []

    inicio = 0
    texto = texto.replace('\n', ' ').strip()

    while inicio < len(texto):
        fim = inicio + tamanho
        trecho = texto[inicio:fim].strip()

        if len(trecho) > 200:
            chunks.append(trecho)

        inicio = fim - sobreposicao

    return chunks


def criar_chunks_do_projeto(nome_projeto):
    nome_projeto = nome_projeto.strip().replace(' ', '_')

    pasta_projeto = BASE_DIR / nome_projeto
    pasta_artigos = pasta_projeto / 'artigos'

    todos_chunks = []

    if not pasta_artigos.exists():
        return []

    pdfs = list(pasta_artigos.glob('*.pdf'))

    for pdf in pdfs:
        texto = extrair_texto_completo_pdf(pdf)
        chunks = dividir_em_chunks(texto)

        for i, chunk in enumerate(chunks, start=1):
            todos_chunks.append({
                'artigo': pdf.name,
                'chunk_id': i,
                'texto': chunk
            })

    caminho_saida = pasta_projeto / 'chunks.json'

    with open(caminho_saida, 'w', encoding='utf-8') as f:
        json.dump(todos_chunks, f, ensure_ascii=False, indent=4)

    return todos_chunks


def carregar_chunks(nome_projeto):
    nome_projeto = nome_projeto.strip().replace(' ', '_')

    caminho = BASE_DIR / nome_projeto / 'chunks.json'

    if not caminho.exists():
        return []

    with open(caminho, 'r', encoding='utf-8') as f:
        return json.load(f)
