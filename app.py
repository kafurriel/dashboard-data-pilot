
import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from metrics import (
    calcular_receita,
    calcular_pedidos,
    calcular_ticket_medio,
    calcular_clientes_unicos,
    calcular_taxa_cancelamento,
    calcular_receita_media_cliente,
    calcular_receita_mensal
)

from tools import TOOLS, executar_ferramenta


# Configuração
st.set_page_config(
    page_title="Data Pilot",
    page_icon="🚀",
    layout="wide"
)

load_dotenv(override=True)


# Conexão com OpenRouter
@st.cache_resource
def conectar_ia():

    chave = os.getenv("OPENROUTER_API_KEY")

    if not chave:
        raise ValueError("Chave do OpenRouter não encontrada.")

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=chave
    )


# Carregar dados
@st.cache_data
def carregar_dados():

    return pd.read_csv(
        "sales_clean.csv",
        sep=";",
        decimal=",",
        encoding="utf-8-sig",
        parse_dates=["data"]
    )


df = carregar_dados()


# Menu lateral
st.sidebar.title("🚀 Data Pilot")

pagina = st.sidebar.radio(
    "Navegação",
    ["Painel de vendas", "Chat com os dados"]
)


# ==========================================
# PAINEL DE VENDAS
# ==========================================

if pagina == "Painel de vendas":

    st.title("📊 Painel de Vendas")
    st.write("Acompanhe os principais indicadores da loja.")

    categorias = ["Todas"] + sorted(
        df["categoria"].dropna().unique().tolist()
    )

    categoria = st.selectbox(
        "Selecione uma categoria:",
        categorias
    )

    receita = calcular_receita(df, categoria)
    pedidos = calcular_pedidos(df, categoria)
    ticket = calcular_ticket_medio(df, categoria)
    clientes = calcular_clientes_unicos(df, categoria)
    cancelamentos = calcular_taxa_cancelamento(df, categoria)
    receita_cliente = calcular_receita_media_cliente(df, categoria)

    col1, col2, col3 = st.columns(3)

    col1.metric("Receita total", f"R$ {receita:,.2f}")
    col2.metric("Pedidos concluídos", pedidos)
    col3.metric("Ticket médio", f"R$ {ticket:,.2f}")

    col4, col5, col6 = st.columns(3)

    col4.metric("Clientes únicos", clientes)
    col5.metric("Taxa de cancelamento", f"{cancelamentos:.2f}%")
    col6.metric("Receita média por cliente", f"R$ {receita_cliente:,.2f}")

    st.divider()

    st.subheader("Receita por mês")

    mensal = calcular_receita_mensal(df, categoria)

    if not mensal.empty:

        grafico = px.bar(
            mensal,
            x="mes",
            y="receita",
            text_auto=".2s",
            title="Receita mensal dos pedidos concluídos",
            labels={
                "mes": "Mês",
                "receita": "Receita (R$)"
            }
        )

        st.plotly_chart(
            grafico,
            use_container_width=True
        )

    else:
        st.info("Não existem vendas concluídas nessa categoria.")


# ==========================================
# CHAT COM OS DADOS
# ==========================================

elif pagina == "Chat com os dados":

    st.title("💬 Chat com os dados")

    st.write(
        "Faça perguntas sobre as vendas. "
        "A IA utilizará ferramentas Python para consultar os indicadores."
    )

    # Histórico da conversa
    if "historico" not in st.session_state:
        st.session_state.historico = []

    # Mostrar mensagens anteriores
    for mensagem in st.session_state.historico:

        with st.chat_message(mensagem["role"]):
            st.markdown(mensagem["content"])

    pergunta = st.chat_input(
        "Ex.: Qual categoria teve maior receita?"
    )

    if pergunta:

        st.session_state.historico.append({
            "role": "user",
            "content": pergunta
        })

        with st.chat_message("user"):
            st.markdown(pergunta)

        with st.chat_message("assistant"):

            with st.spinner("Analisando os dados..."):

                try:

                    client = conectar_ia()

                    mensagens = [
                        {
                            "role": "system",
                            "content": """
Você é o assistente do Data Pilot, um painel de vendas.

Responda sempre em português do Brasil.

REGRAS:
1. Utilize as ferramentas disponíveis para consultar os números.
2. Nunca invente valores ou resultados.
3. Não calcule métricas por conta própria.
4. Se uma pergunta exigir dados, escolha a ferramenta adequada.
5. Explique os resultados de forma simples e objetiva.
6. Formate valores monetários em reais.
7. Se não houver informação suficiente, explique isso ao usuário.
"""
                        }
                    ]

                    # Recuperar histórico
                    for item in st.session_state.historico:
                        mensagens.append({
                            "role": item["role"],
                            "content": item["content"]
                        })

                    # Primeira chamada à IA
                    resposta = client.chat.completions.create(
                        model=os.getenv(
                            "OPENROUTER_MODEL",
                            "openrouter/free"
                        ),
                        messages=mensagens,
                        tools=TOOLS,
                        tool_choice="auto",
                        max_tokens=1000
                    )

                    mensagem_ia = resposta.choices[0].message

                    # Executar ferramentas solicitadas pela IA
                    tentativas = 0

                    while mensagem_ia.tool_calls and tentativas < 5:

                        mensagens.append(
                            mensagem_ia.model_dump(exclude_none=True)
                        )

                        for chamada in mensagem_ia.tool_calls:

                            nome = chamada.function.name

                            argumentos = json.loads(
                                chamada.function.arguments or "{}"
                            )

                            resultado = executar_ferramenta(
                                df,
                                nome,
                                argumentos
                            )

                            mensagens.append({
                                "role": "tool",
                                "tool_call_id": chamada.id,
                                "content": json.dumps(
                                    resultado,
                                    ensure_ascii=False,
                                    default=float
                                )
                            })

                        tentativas += 1

                        resposta = client.chat.completions.create(
                            model=os.getenv(
                                "OPENROUTER_MODEL",
                                "openrouter/free"
                            ),
                            messages=mensagens,
                            tools=TOOLS,
                            tool_choice="auto",
                            max_tokens=1000
                        )

                        mensagem_ia = resposta.choices[0].message

                    if mensagem_ia.tool_calls:
                        texto_resposta = (
                            "Não consegui concluir a consulta após várias "
                            "tentativas. Tente reformular sua pergunta."
                        )
                    else:
                        texto_resposta = (
                            mensagem_ia.content
                            or "Não foi possível gerar uma resposta."
                        )

                except Exception as erro:

                    texto_resposta = (
                        f"Não foi possível consultar a IA. "
                        f"Detalhes: {type(erro).__name__}: {erro}"
                    )

                st.markdown(texto_resposta)

        st.session_state.historico.append({
            "role": "assistant",
            "content": texto_resposta
        })
