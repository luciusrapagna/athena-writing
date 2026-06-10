import json
from pathlib import Path

BASE_DIR = Path('data/projects')


def salvar_configuracao(nome_projeto, configuracao):
    nome_projeto = nome_projeto.strip().replace(' ', '_')
    pasta = BASE_DIR / nome_projeto
    pasta.mkdir(parents=True, exist_ok=True)

    caminho = pasta / 'configuracao.json'

    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(configuracao, f, ensure_ascii=False, indent=4)

    return caminho


def carregar_configuracao(nome_projeto):
    nome_projeto = nome_projeto.strip().replace(' ', '_')
    caminho = BASE_DIR / nome_projeto / 'configuracao.json'

    if not caminho.exists():
        return {}

    with open(caminho, 'r', encoding='utf-8') as f:
        return json.load(f)
