def calcular_robustez(qtd_artigos, objetivo_respondido, hipotese_confirmada, conclusoes_sustentadas):
    score = 40

    if qtd_artigos >= 20:
        score += 25
    elif qtd_artigos >= 10:
        score += 18
    elif qtd_artigos >= 5:
        score += 10
    else:
        score += 4

    if objetivo_respondido == 'Sim':
        score += 15
    elif objetivo_respondido == 'Parcialmente':
        score += 8

    if hipotese_confirmada == 'Sim':
        score += 10
    elif hipotese_confirmada == 'Parcialmente':
        score += 5

    if conclusoes_sustentadas == 'Sim':
        score += 10
    elif conclusoes_sustentadas == 'Parcialmente':
        score += 5

    return min(score, 100)


def classificar_publicabilidade(score):
    if score >= 85:
        return {
            'Revista nacional B2/B1': 'Alta',
            'Revista nacional A4/A3': 'Boa',
            'Revista internacional Q3': 'Possível',
            'Revista internacional Q2/Q1': 'Exige fortalecimento'
        }

    if score >= 70:
        return {
            'Revista nacional B2/B1': 'Boa',
            'Revista nacional A4/A3': 'Possível',
            'Revista internacional Q3': 'Exige ajustes',
            'Revista internacional Q2/Q1': 'Baixa no estado atual'
        }

    return {
        'Revista nacional B2/B1': 'Possível com revisão',
        'Revista nacional A4/A3': 'Exige fortalecimento',
        'Revista internacional Q3': 'Baixa',
        'Revista internacional Q2/Q1': 'Muito baixa no estado atual'
    }


def detectar_fragilidades(qtd_artigos, objetivo_respondido, hipotese_confirmada, conclusoes_sustentadas, possui_limitacoes, possui_lacunas, possui_internacional):
    fragilidades = []

    if qtd_artigos < 10:
        fragilidades.append('Biblioteca científica ainda pequena para uma discussão robusta.')

    if objetivo_respondido != 'Sim':
        fragilidades.append('O objetivo principal ainda não parece totalmente respondido.')

    if hipotese_confirmada == 'Não':
        fragilidades.append('A hipótese inicial não foi confirmada ou precisa ser reformulada.')

    if conclusoes_sustentadas != 'Sim':
        fragilidades.append('As conclusões precisam ser mais diretamente sustentadas pelos resultados.')

    if not possui_limitacoes:
        fragilidades.append('A seção de limitações precisa ser fortalecida.')

    if not possui_lacunas:
        fragilidades.append('As lacunas do conhecimento ainda não estão suficientemente explícitas.')

    if not possui_internacional:
        fragilidades.append('A discussão pode ser fortalecida com literatura internacional.')

    if not fragilidades:
        fragilidades.append('Nenhuma fragilidade crítica identificada nesta avaliação preliminar.')

    return fragilidades


def gerar_recomendacoes(fragilidades):
    recomendacoes = []

    for frag in fragilidades:
        if 'Biblioteca científica' in frag:
            recomendacoes.append('Inserir mais artigos recentes, preferencialmente revisões, estudos internacionais e referências de alto impacto.')
        elif 'objetivo' in frag:
            recomendacoes.append('Revisar a conclusão e explicitar como cada objetivo foi respondido pelos resultados.')
        elif 'hipótese' in frag:
            recomendacoes.append('Reformular a discussão para explicar por que a hipótese foi confirmada, parcialmente confirmada ou refutada.')
        elif 'conclusões' in frag:
            recomendacoes.append('Reduzir afirmações amplas e vincular cada conclusão a resultados específicos.')
        elif 'limitações' in frag:
            recomendacoes.append('Adicionar limitações relacionadas à amostra, delineamento, instrumentos, contexto e generalização.')
        elif 'lacunas' in frag:
            recomendacoes.append('Criar um parágrafo específico sobre lacunas e agenda futura de pesquisa.')
        elif 'internacional' in frag:
            recomendacoes.append('Ampliar a comparação com estudos internacionais e periódicos de maior impacto.')

    if not recomendacoes:
        recomendacoes.append('Manter a coerência estrutural e realizar revisão final de linguagem, citações e referências.')

    return recomendacoes


def gerar_relatorio_orientadora(dados):
    qtd_artigos = dados.get('qtd_artigos', 0)
    objetivo_respondido = dados.get('objetivo_respondido', 'Parcialmente')
    hipotese_confirmada = dados.get('hipotese_confirmada', 'Parcialmente')
    conclusoes_sustentadas = dados.get('conclusoes_sustentadas', 'Parcialmente')
    possui_limitacoes = dados.get('possui_limitacoes', False)
    possui_lacunas = dados.get('possui_lacunas', False)
    possui_internacional = dados.get('possui_internacional', False)

    score = calcular_robustez(
        qtd_artigos,
        objetivo_respondido,
        hipotese_confirmada,
        conclusoes_sustentadas
    )

    publicabilidade = classificar_publicabilidade(score)

    fragilidades = detectar_fragilidades(
        qtd_artigos,
        objetivo_respondido,
        hipotese_confirmada,
        conclusoes_sustentadas,
        possui_limitacoes,
        possui_lacunas,
        possui_internacional
    )

    recomendacoes = gerar_recomendacoes(fragilidades)

    texto = f'''
RELATÓRIO DA ATHENA ORIENTADORA CIENTÍFICA

Índice de Robustez Científica: {score}/100

1. Avaliação geral

O manuscrito apresenta nível de robustez estimado em {score}/100. Esse índice considera o número de artigos utilizados, o grau de resposta ao objetivo, a sustentação das conclusões, a situação da hipótese e a presença de elementos críticos como limitações, lacunas e literatura internacional.

2. Publicabilidade estimada
'''

    for revista, nivel in publicabilidade.items():
        texto += f'\\n- {revista}: {nivel}'

    texto += '''

3. Fragilidades identificadas
'''

    for frag in fragilidades:
        texto += f'\\n- {frag}'

    texto += '''

4. Recomendações da ATHENA
'''

    for rec in recomendacoes:
        texto += f'\\n- {rec}'

    texto += '''

5. Encaminhamento

Recomenda-se revisar o manuscrito a partir das fragilidades apontadas, fortalecendo a relação entre objetivos, resultados, discussão, limitações e lacunas. Após esses ajustes, o texto poderá seguir para a etapa de internacionalização científica, incluindo tradução para o inglês, adaptação de estilo e geração de abstract.
'''

    return texto.strip(), score, publicabilidade, fragilidades, recomendacoes
