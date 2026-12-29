def filtrar_dados(df, categoria=None):
    if categoria is None or categoria == "Todas":
        return df.copy()

    return df[df["categoria"] == categoria].copy()


def calcular_receita(df, categoria=None):
    dados = filtrar_dados(df, categoria)
    return dados.loc[dados["status"] == "concluido", "receita"].sum()


def calcular_pedidos(df, categoria=None):
    dados = filtrar_dados(df, categoria)
    concluidos = dados[dados["status"] == "concluido"]
    return concluidos["pedido_id"].nunique()


def calcular_ticket_medio(df, categoria=None):
    pedidos = calcular_pedidos(df, categoria)

    if pedidos == 0:
        return 0

    return calcular_receita(df, categoria) / pedidos


def calcular_clientes_unicos(df, categoria=None):
    dados = filtrar_dados(df, categoria)
    concluidos = dados[dados["status"] == "concluido"]
    return concluidos["cliente_id"].nunique()


def calcular_taxa_cancelamento(df, categoria=None):
    dados = filtrar_dados(df, categoria)
    total = dados["pedido_id"].nunique()

    cancelados = dados.loc[
        dados["status"] == "cancelado", "pedido_id"
    ].nunique()

    if total == 0:
        return 0

    return cancelados / total * 100


def calcular_receita_media_cliente(df, categoria=None):
    clientes = calcular_clientes_unicos(df, categoria)

    if clientes == 0:
        return 0

    return calcular_receita(df, categoria) / clientes


def calcular_receita_mensal(df, categoria=None):
    dados = filtrar_dados(df, categoria)

    concluidos = dados[
        dados["status"] == "concluido"
    ].copy()

    concluidos["mes"] = (
        concluidos["data"].dt.to_period("M").astype(str)
    )

    return (
        concluidos.groupby("mes")["receita"]
        .sum()
        .reset_index()
    )
