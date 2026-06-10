import json
from pathlib import Path

BASE_DIR = Path('data/projects')


def criar_projeto(nome):
    nome = nome.strip().replace(' ', '_')

    pasta = BASE_DIR / nome

    pasta.mkdir(parents=True, exist_ok=True)

    (pasta / 'uploads').mkdir(exist_ok=True)
    (pasta / 'artigos').mkdir(exist_ok=True)
    (pasta / 'tabelas').mkdir(exist_ok=True)
    (pasta / 'figuras').mkdir(exist_ok=True)

    return pasta


def salvar_json(nome_projeto, arquivo, dados):
    nome_projeto = nome_projeto.strip().replace(' ', '_')

    pasta = BASE_DIR / nome_projeto
    pasta.mkdir(parents=True, exist_ok=True)

    with open(pasta / arquivo, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)


def carregar_json(nome_projeto, arquivo):
    nome_projeto = nome_projeto.strip().replace(' ', '_')

    caminho = BASE_DIR / nome_projeto / arquivo

    if not caminho.exists():
        return {}

    with open(caminho, 'r', encoding='utf-8') as f:
        return json.load(f)


def listar_projetos():
    BASE_DIR.mkdir(parents=True, exist_ok=True)

    return [
        pasta.name
        for pasta in BASE_DIR.iterdir()
        if pasta.is_dir()
    ]
