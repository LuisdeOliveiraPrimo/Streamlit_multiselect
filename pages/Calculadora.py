import streamlit as st

# -- Titulo da Pagina -- #
st.title("Calculadora em streamlit")

# -- Primerio Número -- #
num_1 = st.number_input(label="Digite o primeiro número", format="%1f")

# -- Segundo Número -- #
num_2 = st.number_input(label="Digite o segundo número", format="%1f")

# -- Colunas -- #
col1, col2, col3, col4 = st.columns(4)

# -- Usar o with col1 deixa os botoes um do lado do outro -- #

with col1:
    if st.button(label="Soma", use_container_width=True):
        resultado = num_1 + num_2
        st.write(f"O resultado é {resultado}")
with col2:  
    if st.button(label="Subtração", use_container_width=True):
        resultado = num_1 - num_2
        st.write(f"O resultado é {resultado}")
with col3:
    if st.button(label="Multiplicação", use_container_width=True):
        resultado = num_1 * num_2
        st.write(f"O resultado é {resultado}")
with col4:
    if st.button(label="Divisão", use_container_width=True):
        if num_2 == 0:
            st.error("Não é possível dividir por zero!")
        else:
            resultado = num_1 / num_2
            st.write(f"O resultado é: {resultado}")

# -- Usar o if col1 deixa os botoes um em baixo do outro -- #
# if col1:
#     if st.button(label="Soma", use_container_width=True):
#         resultado = num_1 + num_2
#         st.write(f"O resultado é {resultado}")
# if col2:  
#     if st.button(label="Subtração", use_container_width=True):
#         resultado = num_1 - num_2
#         st.write(f"O resultado é {resultado}")
# if col3:
#     if st.button(label="Multiplicação", use_container_width=True):
#         resultado = num_1 * num_2
#         st.write(f"O resultado é {resultado}")
# if col4:
#     if st.button(label="Divisão", use_container_width=True):
#         if num_2 == 0:
#             st.error("Não é possível dividir por zero!")
#         else:
#             resultado = num_1 / num_2
#             st.write(f"O resultado é: {resultado}")

