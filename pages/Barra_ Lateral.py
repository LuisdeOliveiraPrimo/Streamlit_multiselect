import streamlit as st

# -- Titulo da PAgina -- #
st.title("Elementos da Barra Lateral")

# -- Barra Lateral -- #
st.sidebar.header("Opções da Aplicação")
nome = st.sidebar.text_input(label="Digite o seu nome.")

if nome:  # só entra aqui se a string não for vazia
    st.sidebar.write(f"Olá, {nome}!")

# -- Colunas para organizar o conteúdo principal -- #

col1, col2 = st.columns(2)

with col1:
    st.header("Interações Simples")

    # -- Colocando Widgets que são ferramentas de interação com o usúario tipo o text_inpu ou number_input -- #
    if st.button(label="Me aperte!"):
        st.success("Você clicou no botão")

    valor_slider = st.slider(
        label="Selecione um valor",
        min_value= 0,
        max_value= 100,
        value= 0,
    )
    if valor_slider:  # só entra aqui se a string não for vazia
        st.write(f"O valor selecionado no slader é {valor_slider}")
    
with col2:
    st.header("Informações e Imagens")
    # -- Uma mensagem de informação -- #
    st.info("Está é uma mensagem informativa")

    # -- Podemos inserir imagens com o caminho de um arquivo local ou uma ulr -- #
    st.image(
        image= "https://nascenteazul.com.br/wp-content/uploads/2021/07/cataratas-do-igacu-paisagens-naturais-do-brasil.png",
        # -- Legenda da Imagem -- #
        caption = "Imagem de uma cachoeira no Brasil",
        # -- Pra usar todo o espaço disponivel -- #
        use_container_width=True
    )
    # -- Aviso ded Erro -- #
    st.warning("Atenção esté é um aviso")

# -- Entrada de número e exibição -- #

num = st.number_input(
    label="Digíte um número",
    min_value= 0,
    max_value= 100,
)
if num:  # só entra aqui se a string não for vazia
        st.write(f"Você digirou o número {num}")