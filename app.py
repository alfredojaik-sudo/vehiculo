import pandas as pd
import plotly.express as px
import streamlit as st
     
car_data = pd.read_csv('vehicles_us.csv') # leer los datos
#hist_button = st.button('Construir histograma') # crear un botón
st.title("Proyecto Sprint 7")

# crear una casilla de verificación
build_histogram = st.checkbox('Construir un histograma')

if build_histogram: # si la casilla de verificación está seleccionada
    bins = st.slider("Introduce cantidad de bins",max_value=100,min_value=10,step=2,value=30)
    titulo=st.text_input("Histograma por odometro")
    st.write('Construir un histograma para la columna odómetro')
    fig = px.histogram(car_data, x="odometer",nbins=bins,title=titulo)
    st.plotly_chart(fig, use_container_width=True)

build_dispercion = st.checkbox("Construir un diagrama de dispercion")

if build_dispercion:
    st.write("Construir diagrama de dispercion")
    fig = px.scatter(car_data,x = "odometer", y="price")
    st.plotly_chart(fig,use_container_width=True)


