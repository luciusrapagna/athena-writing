from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from src.discussion.chunker import carregar_chunks


MODEL_NAME = 'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2'


def carregar_modelo():
    return SentenceTransformer(MODEL_NAME)


def recuperar_trechos(nome_projeto, consulta, top_k=5):
    chunks = carregar_chunks(nome_projeto)

    if not chunks:
        return []

    textos = [c['texto'] for c in chunks]

    modelo = carregar_modelo()

    emb_consulta = modelo.encode([consulta])
    emb_textos = modelo.encode(textos)

    similaridades = cosine_similarity(emb_consulta, emb_textos)[0]

    indices = similaridades.argsort()[::-1][:top_k]

    resultados = []

    for idx in indices:
        item = chunks[idx].copy()
        item['similaridade'] = float(similaridades[idx])
        resultados.append(item)

    return resultados
