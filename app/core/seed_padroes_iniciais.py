import sqlite3
from pathlib import Path

DB = Path("app/db/athena_writing.db")

padroes = [
    ("metodologia", "Estudo transversal", "Trata-se de um estudo observacional, transversal, de abordagem quantitativa, desenvolvido com o objetivo de analisar a relação entre as variáveis investigadas."),
    ("metodologia", "Estudo descritivo", "Trata-se de um estudo descritivo, com abordagem quantitativa, realizado a partir da análise sistemática dos dados coletados."),
    ("metodologia", "Revisão integrativa", "Trata-se de uma revisão integrativa da literatura, conduzida com o objetivo de sintetizar evidências científicas disponíveis sobre o tema investigado."),
    ("metodologia", "Critérios de inclusão", "Foram incluídos estudos que atenderam aos critérios previamente definidos, considerando pertinência temática, período de publicação e disponibilidade do texto completo."),
    ("metodologia", "Análise dos dados", "Os dados foram organizados em planilha eletrônica e analisados por meio de estatística descritiva, com apresentação de frequências absolutas e relativas."),

    ("resultados", "Apresentação de frequência", "Observou-se que a maior proporção dos participantes apresentou a característica investigada, evidenciando a relevância do fenômeno no grupo analisado."),
    ("resultados", "Comparação entre grupos", "Ao comparar os grupos avaliados, verificou-se diferença na distribuição dos resultados, sugerindo possível associação entre as variáveis estudadas."),
    ("resultados", "Descrição de achados", "Os resultados demonstraram variações importantes entre as categorias analisadas, permitindo identificar padrões relevantes para a interpretação do fenômeno."),

    ("discussao", "Corroboração", "Os achados do presente estudo corroboram evidências descritas na literatura, reforçando a importância do tema para o contexto investigado."),
    ("discussao", "Divergência", "As divergências observadas em relação a outros estudos podem estar relacionadas a diferenças metodológicas, características da amostra ou contexto de realização da pesquisa."),
    ("discussao", "Implicação", "Esses resultados apresentam implicações relevantes para a prática acadêmica e profissional, especialmente no planejamento de estratégias de intervenção e acompanhamento."),

    ("conclusao", "Síntese conclusiva", "Conclui-se que os resultados obtidos contribuem para a compreensão do fenômeno estudado e reforçam a necessidade de aprofundamento da temática."),
    ("conclusao", "Novos estudos", "Novos estudos são recomendados, com amostras ampliadas e diferentes delineamentos metodológicos, a fim de fortalecer as evidências disponíveis."),
]

con = sqlite3.connect(DB)
cur = con.cursor()

novos = 0
for categoria, titulo, padrao in padroes:
    existe = cur.execute(
        "SELECT COUNT(*) FROM padroes_escrita WHERE categoria=? AND titulo=? AND padrao=?",
        (categoria, titulo, padrao)
    ).fetchone()[0]

    if not existe:
        cur.execute("""
            INSERT INTO padroes_escrita
            (categoria, titulo, area, padrao, observacao, ativo)
            VALUES (?, ?, ?, ?, ?, 1)
        """, (categoria, titulo, "Geral", padrao, "Padrão inicial ATHENA Writing"))
        novos += 1

con.commit()
con.close()

print(f"Padrões iniciais inseridos: {novos}")
