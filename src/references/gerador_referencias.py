def gerar_referencia_abnt(e):
    titulo = e.get('titulo', 'Título não identificado')
    ano = e.get('ano', 's.d.')
    doi = e.get('doi', '')
    arquivo = e.get('arquivo', '')

    ref = f'{titulo}. {ano}.'

    if doi:
        ref += f' DOI: {doi}.'

    if arquivo:
        ref += f' Arquivo: {arquivo}.'

    return ref


def gerar_referencia_vancouver(e, numero):
    titulo = e.get('titulo', 'Title not identified')
    ano = e.get('ano', 'n.d.')
    doi = e.get('doi', '')

    ref = f'{numero}. {titulo}. {ano}.'

    if doi:
        ref += f' doi: {doi}.'

    return ref


def gerar_ris(e):
    titulo = e.get('titulo', 'Título não identificado')
    ano = e.get('ano', '')
    doi = e.get('doi', '')

    ris = 'TY  - JOUR\\n'
    ris += f'TI  - {titulo}\\n'

    if ano:
        ris += f'PY  - {ano}\\n'

    if doi:
        ris += f'DO  - {doi}\\n'

    ris += 'ER  - \\n'

    return ris


def gerar_bibtex(e, idx):
    titulo = e.get('titulo', 'Titulo nao identificado')
    ano = e.get('ano', '')
    doi = e.get('doi', '')

    chave = f'athena{idx}_{ano}' if ano else f'athena{idx}'

    bib = f'@article{{{chave},\\n'
    bib += f'  title = {{{titulo}}},\\n'

    if ano:
        bib += f'  year = {{{ano}}},\\n'

    if doi:
        bib += f'  doi = {{{doi}}},\\n'

    bib += '}\\n'

    return bib


def gerar_todas_referencias(evidencias):
    abnt = []
    vancouver = []
    ris = []
    bibtex = []

    for i, e in enumerate(evidencias, start=1):
        abnt.append(gerar_referencia_abnt(e))
        vancouver.append(gerar_referencia_vancouver(e, i))
        ris.append(gerar_ris(e))
        bibtex.append(gerar_bibtex(e, i))

    return {
        'abnt': '\\n\\n'.join(abnt),
        'vancouver': '\\n\\n'.join(vancouver),
        'ris': '\\n'.join(ris),
        'bibtex': '\\n'.join(bibtex)
    }
