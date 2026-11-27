import streamlit as st
import openpyxl as op
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="transporte", layout="wide")



caminho_arquivo = r"dados_transporte_bh.csv"
tab = pd.read_csv(caminho_arquivo, sep = ";", encoding="utf-8", decimal=",")






st.title("Dados transporte")
st.header("Dados")
st.sidebar.header("Filtros")

escolha = st.sidebar.radio( "O que você quer ver?",["Tabela", "Gráfico"])
if escolha == "Tabela":
    st.header("Tabela")
    st.dataframe(tab)

