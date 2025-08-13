import streamlit as st
import pandas as pd

# -- Titulo da Pagina -- #
st.title("Retorno da Empresa")

# -- Campo para enviar o Arquivo -- #
upload = st.file_uploader(
    label="Envie um arquivo CSV",
    type="csv",
)

# -- Verificando se o arquivo não esta vazio -- #
if upload is not None:
    try:
        # -- Mostrar um predaço do arquico -- #
        df = pd.read_csv(upload)
        st.success("Arquivo enviado com sucesso!")
        st.dataframe(df)

        # -- Plotando grafico de linha -- #
        st.subheader("Investimentos por meio de comunicação")
        df_investimento = df[["TV", "Radio", "Newspaper"]]
        st.line_chart(df_investimento)

        # -- Plotando grafico de Barra -- #
        st.subheader("Retorno")
        df_retorno = df["Sales"]
        st.bar_chart(df_retorno)

    except Exception as e:
        st.error(f"Erro ao carregar o arquivo: {e}. Certifique-se de que é um arquivo CSV valído")
