# 🚀 Data Pilot — Painel de Vendas com Inteligência Artificial

## 📌 Sobre o projeto

O Data Pilot é uma aplicação de análise de vendas desenvolvida em Python, que combina um painel interativo com um assistente de inteligência artificial.

A aplicação permite visualizar indicadores comerciais, acompanhar a receita mensal e consultar informações sobre as vendas por meio de perguntas em português.

O projeto utiliza Python para realizar os cálculos e a inteligência artificial para selecionar as ferramentas adequadas e explicar os resultados.

**Regra principal:** os números são calculados pelo Python. A IA não inventa métricas.

## 🎯 Objetivos

- Analisar dados de vendas.
- Calcular indicadores comerciais.
- Desenvolver um painel interativo.
- Permitir consultas em linguagem natural.
- Integrar ferramentas Python a um modelo de IA.
- Ampliar a análise com novas métricas de negócio.

## 📊 Base de dados

O projeto utiliza uma planilha de vendas (`sales.csv`) disponibilizada como base para o desafio.

A base possui 500 registros e 10 colunas:

- `pedido_id`: identificação do pedido.
- `data`: data da venda.
- `produto`: produto comercializado.
- `categoria`: categoria do produto.
- `cliente_id`: identificação do cliente.
- `cidade`: cidade do cliente.
- `canal`: canal de venda.
- `quantidade`: quantidade de unidades.
- `preco_unitario`: preço por unidade.
- `status`: situação do pedido.

Os dados passam por limpeza, padronização e tratamento antes de serem utilizados na aplicação.

## 🛠️ Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- OpenAI SDK
- OpenRouter
- Python-dotenv
- Google Colab

## ⚙️ Funcionalidades

### 1. Painel de vendas

O painel apresenta:

- Receita total.
- Quantidade de pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Taxa de cancelamento.
- Receita média por cliente.
- Gráfico de receita mensal.
- Filtro por categoria.

### 2. Assistente de IA

O chat permite fazer perguntas em português sobre os dados de vendas.

O modelo utiliza chamadas de ferramentas (*Function Calling*) para selecionar as funções Python responsáveis pelos cálculos.

### 3. Ferramentas disponíveis

| Ferramenta | Descrição |
|---|---|
| `consultar_receita` | Calcula a receita total. |
| `consultar_pedidos` | Consulta pedidos concluídos. |
| `consultar_ticket_medio` | Calcula o ticket médio. |
| `consultar_clientes` | Consulta clientes únicos. |
| `consultar_cancelamentos` | Calcula a taxa de cancelamento. |
| `consultar_receita_por_cliente` | Calcula a receita média por cliente. |
| `consultar_receita_mensal` | Consulta a receita por mês. |
| `consultar_categoria_mais_vendida` | Identifica a categoria com maior receita. |

## 📈 Resultados da análise

Os indicadores gerais obtidos na base foram:

| Indicador | Resultado |
|---|---:|
| Registros analisados | 500 |
| Pedidos concluídos | 295 |
| Pedidos cancelados | 205 |
| Receita total | R$ 653.416,96 |
| Ticket médio | R$ 2.214,97 |
| Clientes únicos | 94 |
| Taxa de cancelamento | 41,00% |
| Receita média por cliente | R$ 6.951,24 |

### Receita mensal

O mês de dezembro de 2025 apresentou a maior receita, totalizando R$ 85.634,82.

### Categoria de maior receita

A categoria **Acessórios** apresentou a maior receita, totalizando aproximadamente R$ 149.505,11.

## 💡 Melhoria implementada

Além das funcionalidades propostas no desafio, foi desenvolvida a métrica **Receita Média por Cliente**.

Ela permite analisar quanto cada cliente representa, em média, na receita dos pedidos concluídos.

Também foi criada uma ferramenta específica para que o assistente de IA consulte essa métrica.

## 📸 Demonstração do Projeto

### Dashboard de Vendas

![Dashboard de Vendas](imagens/dashboard%20vendas.png)

### Chat com Inteligência Artificial

![Chat com IA](imagens/dashboard%20chat.png)

## 📁 Estrutura do projeto

```text
data-pilot-dashboard/
├── imagens/
│   ├── dashboard chat.png
│   └── dashboard vendas.png
├── app.py
├── metrics.py
├── tools.py
├── sales_clean.csv
├── README.md
└── requirements.txt
```

## ▶️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/data-pilot-dashboard.git
```

### 2. Acessar a pasta

```bash
cd data-pilot-dashboard
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar a chave do OpenRouter

Crie um arquivo `.env` na pasta do projeto, utilizando o `.env.example` como referência.

Configure:

```env
OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
```

A chave pode ser obtida em https://openrouter.ai/keys.

**Importante:** nunca compartilhe ou publique o arquivo `.env`.

### 5. Executar a aplicação

```bash
streamlit run app.py
```

A aplicação será aberta no navegador.

## 👩‍💻 Autoria

Projeto desenvolvido como parte de um desafio prático da DIO (Digital Innovation One), com foco em análise de dados, Python, visualização de informações e integração de inteligência artificial.
