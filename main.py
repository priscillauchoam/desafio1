import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="DashVacina",
    layout="wide"
)

df = pd.read_csv('vacinacao_corrigido.csv', sep=',')

st.title("DASHVACINA: Um Dashboard sobre os Dados de Vacinação")

df['date'] = pd.to_datetime(df['date'])

# Gráfico 1: Total de pessoas vacinadas por data e país

fig1 = px.line(
    df,
    x='date',
    y='total_vaccinations',
    color='location',
    title='Total de pessoas vacinadas por data e país - OMS'
)

fig1.update_layout(
    xaxis_title='Data',
    yaxis_title='Total de pessoas vacinadas'
)

# Gráfico 2: Comparação entre países

df_recorte1 = df.query(
    'location == "BRASIL" or location == "INDIA" or location == "UNITED STATES"'
)

fig2 = px.pie(
    df_recorte1,
    values='people_fully_vaccinated',
    names='location',
    title='Dados comparativos de pessoas totalmente vacinadas'
)

# Gráfico 3: Comparação entre Ásia e China

df_recorte2 = df.query(
    'location == "ASIA" or location == "CHINA"'
)

fig3 = px.histogram(
    df_recorte2,
    x='date',
    y='daily_vaccinations',
    color='location',
    title='Dados comparativos de pessoas diariamente vacinadas',
    barmode='group'
)

fig3.update_layout(
    xaxis_title='Data',
    yaxis_title='Total'
)

# Exibição dos gráficos no Streamlit

st.plotly_chart(fig1, use_container_width=True)

st.plotly_chart(fig2, use_container_width=True)

st.plotly_chart(fig3, use_container_width=True)
