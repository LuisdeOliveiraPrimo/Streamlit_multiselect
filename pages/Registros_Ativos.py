import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from datetime import datetime

# Lendo o CSV
df = pd.read_csv("bases\\registro.csv")

# Verificar o nome correto da coluna de data
colunas = df.columns.str.strip()  # remove espaços extras
df.columns = colunas

# Ajustar a coluna de data
if "Data" not in df.columns:
    # Tente detectar automaticamente a coluna de data
    possiveis_datas = [c for c in df.columns if "data" in c.lower()]
    if len(possiveis_datas) > 0:
        df.rename(columns={possiveis_datas[0]: "Data"}, inplace=True)
    else:
        st.error("Não foi possível encontrar uma coluna de data no CSV.")
        st.stop()

df["Data"] = pd.to_datetime(df["Data"], dayfirst=True, errors='coerce')  # converte e ignora erros

# Função para mostrar a tabela
@st.cache_data
def formatando_tabela(df_filtrado):
    st.title("Tabela de Ativos")
    st.text("Essa tabela representa todos os ativos registrados e que serão analisados.")

    # Formatação de colunas numéricas
    if "Valor do Ativo" in df_filtrado.columns:
        df_filtrado["Valor do Ativo"] = df_filtrado["Valor do Ativo"].map(
            lambda x: f"R$ {x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        )
    if "% do Valor do Ativo" in df_filtrado.columns:
        df_filtrado["% do Valor do Ativo"] = df_filtrado["% do Valor do Ativo"].map(lambda x: f"{x:.2f}%")
    if "Taxa de interoperabilidade" in df_filtrado.columns:
        df_filtrado["Taxa de interoperabilidade"] = df_filtrado["Taxa de interoperabilidade"].map(lambda x: f"{x:.2f}%")

    # Exibir tabela com rolagem
    st.dataframe(df_filtrado, use_container_width=True, height=500)

# Filtro de ativos (multiselect)
def filtro_ativos(df):
    opcoes = df["Tipo do Ativo"].unique().tolist()
    escolha = st.multiselect(
        "Selecione os Ativos",
        options=opcoes,
        default=opcoes,  # todos selecionados por padrão
        key="filtro_ativos"
    )
    df_filtrado = df[df["Tipo do Ativo"].isin(escolha)]
    return df_filtrado

# Filtro de data
def filtro_data(df):
    data_padrao = datetime.today()
    escolha_data = st.date_input(
        "Filtrar por Data",
        value=data_padrao,
        key="filtro_data"
    )
    df_filtrado = df[df["Data"].dt.date == escolha_data]
    return df_filtrado

# Função para criar gráfico de pizza
def grafico_pizza(df_filtrado):
    contagem = df_filtrado["Tipo do Ativo"].value_counts()
    if len(contagem) == 0:
        st.warning("Não há dados para o gráfico nesta seleção.")
        return

    fig, ax = plt.subplots(figsize=(5,5))
    wedges, texts, autotexts = ax.pie(
        contagem.values,
        labels=contagem.index,
        autopct='%1.1f%%',
        startangle=90,
        textprops={'color':'black'}  # ajuste automático para fundo claro
    )
    ax.axis('equal')
    st.pyplot(fig)

# Layout principal
st.sidebar.header("Filtros")
df_filtrado_ativos = filtro_ativos(df)
df_filtrado_data = filtro_data(df)

# Combinar filtros
df_final = df_filtrado_ativos.merge(df_filtrado_data, how="inner")

# Mostrar tabela
formatando_tabela(df_final)


