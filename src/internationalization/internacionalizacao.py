def gerar_abstract_ingles(titulo, objetivo, metodologia, resultados, conclusao):
    return f'''
ABSTRACT

Background: {titulo}

Objective: {objetivo}

Methods: {metodologia}

Results: {resultados}

Conclusion: {conclusao}

Keywords: scientific writing; academic research; evidence-based discussion; manuscript preparation.
'''.strip()


def gerar_highlights(resultados, conclusao):
    return f'''
HIGHLIGHTS

• The study presents relevant findings based on the analyzed results.
• The results contribute to the understanding of the investigated phenomenon.
• The discussion integrates empirical findings with scientific evidence.
• The conclusions highlight practical and scientific implications.
• Future studies should address the remaining knowledge gaps.
'''.strip()


def gerar_carta_editor(titulo, revista=''):
    revista_txt = revista if revista else 'the selected journal'

    return f'''
Dear Editor,

We are pleased to submit the manuscript entitled "{titulo}" for consideration for publication in {revista_txt}.

The manuscript presents original findings and discusses their scientific and practical implications based on the available evidence. We believe that the study may contribute to the field by addressing relevant aspects of the investigated topic and by identifying future research perspectives.

The authors declare that the manuscript is original, has not been published previously, and is not under consideration elsewhere.

Thank you for considering our submission.

Sincerely,

The authors
'''.strip()


def gerar_versao_ingles_cientifico(texto_portugues):
    return f'''
SCIENTIFIC ENGLISH VERSION - DRAFT

The following section should be reviewed by the author or by a professional translator before journal submission.

{text_portugues_placeholder(texto_portugues)}
'''.strip()


def text_portugues_placeholder(texto):
    return (
        'This module currently prepares the structure for scientific English translation. '
        'In the next version, this function may be connected to an AI translation engine. '
        'Original text preserved below for review:\\n\\n'
        + texto
    )
