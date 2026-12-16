import os
import json

from google import genai
from google.genai import types

from app.schemas import MapaAtorRede
from app.prompt import instrucao_tar
from app.visualize import gerar_grafo_interativo


PROJECT_ID = (
    os.getenv("GOOGLE_CLOUD_PROJECT")
    or os.getenv("VERTEX_PROJECT_ID")
)
LOCATION = (
    os.getenv("GOOGLE_CLOUD_LOCATION")
    or os.getenv("VERTEX_LOCATION")
    or "us-central1"
)
MODEL_NAME = os.getenv("GEMINI_MODEL") or "gemini-2.5-flash"


def criar_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if PROJECT_ID:
        return genai.Client(
            vertexai=True,
            project=PROJECT_ID,
            location=LOCATION,
        )

    if api_key:
        return genai.Client(api_key=api_key)

    raise RuntimeError(
        "Credenciais não configuradas. Defina GOOGLE_CLOUD_PROJECT "
        "(para Vertex AI) ou GEMINI_API_KEY (para Gemini Developer API)."
    )


def processar_pasta(caminho_pasta, client=None):
    mapa_global = {
        "actantes": [],
        "translacoes": []
    }

    if not os.path.exists(caminho_pasta):
        print(
            f"Pasta '{caminho_pasta}' não encontrada. "
            "Criando diretório vazio..."
        )
        os.makedirs(caminho_pasta)
        return mapa_global

    arquivos = sorted(
        f
        for f in os.listdir(caminho_pasta)
        if f.endswith(".txt")
    )

    if not arquivos:
        print(
            f"Nenhum arquivo .txt encontrado em "
            f"'{caminho_pasta}'."
        )
        return mapa_global

    if client is None:
        client = criar_client()

    for arquivo in arquivos:

        caminho_arquivo = os.path.join(
            caminho_pasta,
            arquivo
        )

        with open(
            caminho_arquivo,
            "r",
            encoding="utf-8"
        ) as f:
            conteudo = f.read()

        print(f"Processando arquivo: {arquivo}")

        try:

            resposta = client.models.generate_content(
                model=MODEL_NAME,
                contents=[
                    instrucao_tar,
                    conteudo
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=MapaAtorRede,
                ),
            )

            dados = json.loads(resposta.text)

            mapa_global["actantes"].extend(
                dados.get("actantes", [])
            )

            mapa_global["translacoes"].extend(
                dados.get("translacoes", [])
            )

        except Exception as e:

            print(
                f"Erro ao processar "
                f"'{arquivo}': {e}"
            )

    return mapa_global


def main():

    caminho_documentos = "./documentos"

    dados_extraidos = processar_pasta(
        caminho_documentos,
    )

    if dados_extraidos["actantes"]:

        gerar_grafo_interativo(
            dados_extraidos,
            output_path="mapa_ator_rede.html"
        )

    else:

        print(
            "Nenhum dado extraído "
            "para gerar o grafo."
        )


if __name__ == "__main__":
    main()