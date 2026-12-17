import streamlit as st
st.title("Python for Analitycs Ed. 65")
st.sidebar.image("dmc.png", width = 200)
st.sidebar.title("Parámetros")

st.write("Elaborado por: Jehnmar")

st.image("Python.png", width = 300)

Modulo = st.sidebar.selectbox("Selecciona un modulo",["Listas","Arreglos","Funciones","POO"])

if modulo == "Listas":
  inicio_lista = st.number_input("ingrese valor rango inicial", value = 0)
  fin_lista = st.number_input("ingrese valor rango final", value = 25)
  lista = list(range(inicio_lista, fin_lista))
  st.write(lista)
elif modulo == "Arreglos":
  st.write("Se encuentra en el módulo de arreglos")
elif modulo == "Funciones":
  st.write("Se encuentra en el módulo de funciones")
else:
  st.write("Se encuentra en el módulo de POO")
