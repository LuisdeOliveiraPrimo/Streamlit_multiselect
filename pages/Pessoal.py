import streamlit as st

#---- Colocando um titulo ----#
st.title('Meu perfil')

#---- Fazendo um cabeçãlho ----#
st.header("Bem-Vindo ao meu Perfil 👋")

#---- Usar o st.markdown() pasa as informações do perfil ----#
st.markdown(""" Meu nome é Luis de Oliveira Primo, atualmente curso Analise e Desenvolvimento de Sistemas pela Universidade paulista, sempre fui apaixonado por programação
e coisas relacionadas. Mas quando descobri a linguagem *Python*, sabia que com isso que eu queria trabalhar.
* Análise de Dados
* Automação
* Dash Boards interativos
* Visão Computacional
""")

#---- Usar o st.write() pasa ----#
st.write("Espero que tenha gostado")