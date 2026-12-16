from typing import Literal

from pydantic import BaseModel, Field


CategoriaActante = Literal["humano", "tecnico", "institucional", "natural"]


class Actante(BaseModel):
    """Entidade humana ou não-humana com agência na rede sociotécnica."""

    id_nome: str = Field(
        description=(
            "Nome identificador único e conciso do actante (ex.: 'Sensores IoT', "
            "'Comunidade Ribeirinha'). Deve ser reutilizado exatamente igual em "
            "origem_id e destino_id das translações."
        )
    )
    categoria: CategoriaActante = Field(
        description=(
            "Categoria ontológica do actante: 'humano' (pessoas, grupos, operadores), "
            "'tecnico' (softwares, sensores, máquinas, documentos, artefatos), "
            "'institucional' (leis, agências, planos, órgãos reguladores) ou "
            "'natural' (rios, chuvas, bacias hidrográficas, ecossistemas)."
        )
    )
    papel_na_rede: str = Field(
        description=(
            "Descrição objetiva do papel desempenhado pelo actante e de como ele "
            "atua ou medeia transformações na rede analisada."
        )
    )


class Translacao(BaseModel):
    """Relação de mediação/translação entre dois actantes."""

    origem_id: str = Field(
        description="Identificador exato (id_nome) do actante de origem."
    )
    destino_id: str = Field(
        description="Identificador exato (id_nome) do actante de destino."
    )
    acao_mediadora: str = Field(
        description=(
            "Verbo ou frase curta que descreve a ação mediadora pela qual a origem "
            "transforma, mobiliza, condiciona ou traduz o destino."
        )
    )


class MapaAtorRede(BaseModel):
    """Estrutura completa da rede ator-rede extraída de um documento."""

    actantes: list[Actante] = Field(
        default_factory=list,
        description="Lista de todos os actantes humanos e não-humanos identificados.",
    )
    translacoes: list[Translacao] = Field(
        default_factory=list,
        description="Lista de translações direcionadas entre os actantes listados.",
    )
