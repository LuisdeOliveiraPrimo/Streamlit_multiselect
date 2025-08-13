import streamlit as st
import pandas as pd
import numpy as np

# -- Tirulo da Pagina -- #
st.title("Trabalhando com dados e gráficos")

# -- Cabeçalho -- #
st.header("Gernado e exibindo dados aleatorios")

# -- Gerar um DataFrame de exemplo -- #
df = pd.DataFrame(
    np.random.randn(21, 3,), # 20 linhas e 3 colunas de números aleatórios 
    columns=["A", "B", "C"] # nome das colunas
)

# -- Exibir o data Frame de forma interativa -- #
st.subheader("Aqui é um DataFrame gerado aleatóriamente")
st.dataframe(df)

# -- Exibir gráficos simples -- #
st.subheader("Gráficos simples com dados")
st.line_chart(df) # Gárafico de linha com as colunas do DataFrame
st.bar_chart(df) # Gráfico de barras

# -- Exemplo com upload de arquivo -- #
st.subheader("Carregando dados de um arquivo csv: ")
upload = st.file_uploader(
    label="Escolha um arquivo csv", # Pra dizer oque tem que ser enviado
    type="csv" # Para falar o tipo do arquivo, não é obrigatorio
)

if upload is not None:
    try:
        # -- Mostrar um pedaço do arquivo -- #
        df_upload = pd.read_csv(upload)
        st.success("Arquivo caregado com sucesso!")
        st.write("As primeiras 5 linhas do seu arquivo.")
        st.dataframe(df_upload.head())

        # -- Tentar plotar as duas primeiras colunas se existirem -- #
        if df_upload.shape[1] >= 2: # o shape significa que se as colunas são maiores ou iguas a 2, então o shape retorna a dimenssão da tabela, primeiro linhas e depois colunas
            st.subheader("Grafico das duas primeiras colunas")
            st.line_chart(df_upload.iloc[:,:2])
        else:
            st.info("Seu arquivo tem menos de duas colunas")
        

    except Exception as e:
        st.error(f"Erro ao carregar o arquivo: {e}. Certifique-se de que é um arquivo csv valído")