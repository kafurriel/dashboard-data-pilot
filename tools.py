
from metrics import (
    calcular_receita,
    calcular_pedidos,
    calcular_ticket_medio,
    calcular_clientes_unicos,
    calcular_taxa_cancelamento,
    calcular_receita_media_cliente,
    calcular_receita_mensal
)


# Ferramentas disponíveis para a IA
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "consultar_receita",
            "description": "Calcula a receita total dos pedidos concluídos. Pode filtrar por categoria.",
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {
                        "type": "string",
                        "description": "Categoria desejada ou Todas."
                    }
                },
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_pedidos",
            "description": "Retorna a quantidade de pedidos concluídos. Pode filtrar por categoria.",
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {"type": "string"}
                },
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_ticket_medio",
            "description": "Calcula o ticket médio dos pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {"type": "string"}
                },
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_clientes",
            "description": "Retorna a quantidade de clientes únicos com pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {"type": "string"}
                },
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_cancelamentos",
            "description": "Calcula a taxa de cancelamento sobre todos os pedidos.",
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {"type": "string"}
                },
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_receita_por_cliente",
            "description": "Calcula a receita média por cliente único com pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {
                    "categoria": {"type": "string"}
                },
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_receita_mensal",
            "description": "Consulta a receita dos pedidos concluídos por mês. Pode receber um mês no formato AAAA-MM e uma categoria.",
            "parameters": {
                "type": "object",
                "properties": {
                    "mes": {
                        "type": "string",
                        "description": "Mês no formato AAAA-MM, por exemplo 2025-12."
                    },
                    "categoria": {"type": "string"}
                },
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_categoria_mais_vendida",
            "description": "Identifica a categoria com maior receita entre os pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    }
]


# Executar somente ferramentas autorizadas
def executar_ferramenta(df, nome, argumentos):

    categoria = argumentos.get("categoria")

    if categoria and categoria != "Todas":
        categorias_validas = df["categoria"].dropna().unique().tolist()

        if categoria not in categorias_validas:
            return {
                "erro": "Categoria não encontrada.",
                "categorias_disponiveis": categorias_validas
            }

    if nome == "consultar_receita":
        resultado = calcular_receita(df, categoria)

    elif nome == "consultar_pedidos":
        resultado = calcular_pedidos(df, categoria)

    elif nome == "consultar_ticket_medio":
        resultado = calcular_ticket_medio(df, categoria)

    elif nome == "consultar_clientes":
        resultado = calcular_clientes_unicos(df, categoria)

    elif nome == "consultar_cancelamentos":
        resultado = calcular_taxa_cancelamento(df, categoria)

    elif nome == "consultar_receita_por_cliente":
        resultado = calcular_receita_media_cliente(df, categoria)

    elif nome == "consultar_receita_mensal":

        mensal = calcular_receita_mensal(df, categoria)
        mes = argumentos.get("mes")

        if mes:
            mensal = mensal[mensal["mes"] == mes]

        resultado = mensal.to_dict(orient="records")

    elif nome == "consultar_categoria_mais_vendida":

        concluidos = df[df["status"] == "concluido"]

        ranking = (
            concluidos.groupby("categoria")["receita"]
            .sum()
            .sort_values(ascending=False)
        )

        resultado = {
            "categoria": ranking.index[0],
            "receita": float(ranking.iloc[0])
        } if not ranking.empty else None

    else:
        return {"erro": "Ferramenta não autorizada."}

    return {"resultado": resultado}
