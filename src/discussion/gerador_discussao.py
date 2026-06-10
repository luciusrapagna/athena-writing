

def montar_citacao(trecho, indice, estilo):
    autores = str(trecho.get("autores", "")).strip()
    ano = str(trecho.get("ano", "")).strip()

    if estilo == "Vancouver":
        return f"({indice})"

    if autores:
        primeiro = autores.split(";")[0]
        sobrenome = primeiro.split()[-1].upper()

        if ano:
            return f"({sobrenome}, {ano})"

        return f"({sobrenome})"

    if ano:
        return f"(Autor, {ano})"

    return "(Autor)"


def gerar_discussao(resultados_texto, trechos_recuperados, configuracao=None, metodologia_texto=''):
    configuracao = configuracao or {}

    nivel = configuracao.get('nivel_escrita', 'Graduação')
    idioma = configuracao.get('idioma', 'Português')
    area = configuracao.get('area', '')

    if not resultados_texto:
        resultados_texto = 'Os resultados ainda não foram informados.'

    if not trechos_recuperados:
        trechos_recuperados = []

    if idioma == 'Inglês':
        titulo = '4. DISCUSSION'
    elif idioma == 'Espanhol':
        titulo = '4. DISCUSIÓN'
    else:
        titulo = '4. DISCUSSÃO'

    literatura = ''

    for i, trecho in enumerate(trechos_recuperados[:5], start=1):
        artigo = trecho.get('artigo', 'artigo não identificado')
        texto = trecho.get('texto', '')
        texto_curto = texto[:900].strip()

        citacao = montar_citacao(
            trecho,
            i,
            estilo_citacao
        )

        literatura += f'''

Evidência {i} {citacao}

Artigo: {artigo}

{texto_curto}
'''

    if idioma == 'Inglês':
        return f'''
{titulo}

4.1 Interpretation of the findings

The results presented in this study indicate relevant patterns that contribute to the understanding of the investigated phenomenon. The descriptive findings suggest that the observed variables should be interpreted in relation to the methodological design and the scientific context of the study.

4.2 Comparison with the literature

The scientific excerpts retrieved from the uploaded articles provide a basis for comparing the study findings with previous evidence. The following excerpts were considered relevant for this discussion:{literatura}

4.3 Agreements with previous studies

Some of the retrieved evidence appears to support the patterns observed in the present results, suggesting consistency between the findings of this study and the available literature.

4.4 Divergences and possible explanations

Potential divergences may be related to methodological differences, study populations, sample characteristics, instruments, context, or analytical approaches.

4.5 Scientific and practical implications

In the field of {area}, these findings may contribute to the refinement of research questions, methodological decisions, and practical applications.

4.6 Limitations

The main limitations should be interpreted considering the study design, sample characteristics, data collection procedures, and the scope of the available evidence.
'''.strip()

    if idioma == 'Espanhol':
        return f'''
{titulo}

4.1 Interpretación de los resultados

Los resultados presentados en este estudio indican patrones relevantes que contribuyen a la comprensión del fenómeno investigado. Los hallazgos descriptivos deben interpretarse en relación con el diseño metodológico y el contexto científico del estudio.

4.2 Comparación con la literatura

Los fragmentos científicos recuperados de los artículos enviados proporcionan una base para comparar los hallazgos del estudio con evidencias previas. Los siguientes fragmentos fueron considerados relevantes para esta discusión:{literatura}

4.3 Concordancias con estudios previos

Parte de la evidencia recuperada parece apoyar los patrones observados en los resultados, lo que sugiere consistencia entre los hallazgos de este estudio y la literatura disponible.

4.4 Divergencias y posibles explicaciones

Las posibles divergencias pueden estar relacionadas con diferencias metodológicas, poblaciones de estudio, características de la muestra, instrumentos, contexto o enfoques analíticos.

4.5 Implicaciones científicas y prácticas

En el campo de {area}, estos hallazgos pueden contribuir al refinamiento de preguntas de investigación, decisiones metodológicas y aplicaciones prácticas.

4.6 Limitaciones

Las principales limitaciones deben interpretarse considerando el diseño del estudio, las características de la muestra, los procedimientos de recolección de datos y el alcance de la evidencia disponible.
'''.strip()

    texto = f'''
{titulo}

4.1 Interpretação dos resultados

Os resultados apresentados neste estudo indicam padrões relevantes para a compreensão do fenômeno investigado. A descrição dos achados permite reconhecer tendências, distribuições e variações que devem ser interpretadas em articulação com o delineamento metodológico adotado.

Síntese dos resultados considerados:
{resultados_texto}

'''

    if nivel in ['Mestrado', 'Doutorado', 'Artigo A1']:
        texto += '''
Em termos analíticos, os achados não devem ser compreendidos apenas como descrições isoladas, mas como elementos que dialogam com o campo científico no qual o estudo está inserido. Essa perspectiva permite ampliar a interpretação dos resultados e situá-los em relação às evidências previamente produzidas.
'''
    else:
        texto += '''
De forma geral, os resultados contribuem para a compreensão do objeto de estudo e auxiliam na organização das principais informações encontradas.
'''

    texto += f'''

4.2 Comparação com a literatura

A comparação com a literatura foi realizada a partir dos trechos científicos recuperados da biblioteca de evidências do projeto. Esses trechos permitem aproximar os resultados do presente estudo de achados previamente descritos em pesquisas relacionadas.
{literatura}

4.3 Concordâncias com estudos prévios

Os trechos recuperados indicam possíveis pontos de convergência entre os resultados deste estudo e a literatura científica analisada. Essas concordâncias sugerem que parte dos padrões observados encontra respaldo em evidências previamente publicadas, fortalecendo a consistência interpretativa dos achados.

4.4 Divergências e possíveis explicações

Eventuais divergências entre os resultados encontrados e os estudos consultados podem decorrer de diferenças metodológicas, características da amostra, contexto de realização da pesquisa, instrumentos utilizados ou recortes analíticos distintos. Essas diferenças não devem ser interpretadas como inconsistências absolutas, mas como elementos que ampliam a compreensão crítica do fenômeno investigado.

4.5 Implicações científicas e práticas
'''

    if area:
        texto += f'''
No campo de {area}, os resultados podem contribuir para o aprimoramento de estratégias de pesquisa, intervenção, formação, gestão ou tomada de decisão, conforme a natureza do estudo desenvolvido.
'''
    else:
        texto += '''
Os resultados podem contribuir para o aprimoramento de estratégias de pesquisa, intervenção, formação, gestão ou tomada de decisão, conforme a natureza do estudo desenvolvido.
'''

    texto += '''
Além disso, a integração entre os achados empíricos e as evidências científicas permite ampliar a relevância acadêmica do estudo, especialmente quando os resultados apontam padrões ainda pouco explorados ou insuficientemente discutidos na literatura.

4.6 Limitações do estudo

As limitações do estudo devem ser compreendidas à luz do delineamento metodológico, das características da amostra, dos instrumentos utilizados e do escopo dos dados analisados. Estudos com amostras restritas, recorte institucional específico ou coleta realizada em um único contexto podem apresentar limitações quanto à generalização dos resultados.

4.7 Lacunas e perspectivas futuras

A análise integrada dos resultados e da literatura permite identificar lacunas que poderão orientar investigações futuras. Recomenda-se que novos estudos ampliem o número de participantes, incluam diferentes contextos institucionais ou territoriais e explorem variáveis complementares capazes de aprofundar a compreensão do fenômeno investigado.
'''

    return texto.strip()
