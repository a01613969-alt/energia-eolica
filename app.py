import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression

# Cargar y preparar los datos
df = pd.read_csv("Energia_eolica_final.csv")
df = df.dropna()

X = df[["Velocidad_Viento_ms", "Temperatura_Ambiente_C",
        "Presion_Atmosferica_hPa"]]
y = df["Eficiencia_Energetica_kWh"]

# Entrenar el modelo
modelo = LinearRegression()
modelo.fit(X, y)

# Mostrar el título y la imagen
st.title("Predicción de eficiencia energética de una turbina")
st.image("turbina.jpg", caption="Turbina eólica")

# Pedir los datos al usuario
velocidad = st.number_input("Velocidad del viento (m/s)", value=12.0)
temperatura = st.number_input("Temperatura ambiente (°C)", value=20.0)
presion = st.number_input("Presión atmosférica (hPa)", value=1000.0)

# Calcular y mostrar la predicción
if st.button("Predecir"):
    datos_nuevos = pd.DataFrame(
        [[velocidad, temperatura, presion]], columns=X.columns
    )

    prediccion = modelo.predict(datos_nuevos)
    st.write("Eficiencia energética esperada:", round(prediccion[0], 2), "kWh")
