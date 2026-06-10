import sqlite3
import re
from pathlib import Path

DB = Path("app/db/athena_writing.db")


def limpar_texto(txt):
    txt = txt or ""
    txt = re.sub(r"\s+", " ", txt)
    return txt.strip()


def dividir_em_chunks(texto, tamanho=900, sobreposicao=150):
    texto = limpar_texto(texto)
    if not texto:
        return []

    if len(texto) <= tamanho:
        return [texto]

    chunks = []
    inicio = 0

    while inicio < len(texto):
        fim = inicio + tamanho
        trecho = texto[inicio:fim].strip()

        if len(trecho) > 80:
            chunks.append(trecho)

        inicio = fim - sobreposicao

        if inicio < 0:
            inicio = fim

    return chunks


def classificar_tipo_trecho(texto):
    t = texto.lower()

    if any(x in t for x in ["objetivo", "este estudo", "investigar", "avaliar"]):
        return "objetivo"
    if any(x in t for x in ["método", "metodologia", "amostra", "coleta de dados"]):
        return "metodologia"
    if any(x in t for x in ["resultado", "observou-se", "foi encontrado", "associou-se"]):
        return "resultado"
    if any(x in t for x in ["conclui", "conclusão", "sugere", "evidencia"]):
        return "conclusão"

    return "trecho científico"


def main():
    con = sqlite3.connect(DB)
    cur = con.cursor()

    cur.execute("""
        SELECT id, titulo, area, palavras_chave, texto_completo, resumo
        FROM documentos
    """)

    docs = cur.fetchall()

    total_trechos = 0

    for documento_id, titulo, area, palavras_chave, texto_completo, resumo in docs:
        texto_base = texto_completo or resumo or ""

        cur.execute("DELETE FROM trechos_cientificos WHERE documento_id = ?", (documento_id,))

        chunks = dividir_em_chunks(texto_base)

        for chunk in chunks:
            tipo = classificar_tipo_trecho(chunk)

            cur.execute("""
                INSERT INTO trechos_cientificos
                (documento_id, tipo_trecho, titulo, area, conteudo, palavras_chave)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                documento_id,
                tipo,
                titulo,
                area,
                chunk,
                palavras_chave
            ))

            total_trechos += 1

        print(f"Documento {documento_id} | {titulo} | trechos extraídos: {len(chunks)}")

    con.commit()
    con.close()

    print(f"Total de documentos processados: {len(docs)}")
    print(f"Total de trechos gravados: {total_trechos}")


if __name__ == "__main__":
    main()
