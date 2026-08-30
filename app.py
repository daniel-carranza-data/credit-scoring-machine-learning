import streamlit as st
import pandas as pd
import joblib

# Configuración de la interfaz web
st.set_page_config(page_title="Evaluación de Riesgo Crediticio", page_icon="📊", layout="wide")

st.title("📊 Sistema de Evaluación de Riesgo Crediticio")
st.write("Ingrese los datos del cliente para evaluar la viabilidad del crédito en tiempo real.")

# Cargar modelo y escalador
@st.cache_resource
def cargar_componentes():
    model = joblib.load("modelo_credit_scoring.pkl")
    scaler = joblib.load("scaler.pkl")
    return model, scaler

try:
    model, scaler = cargar_componentes()
except Exception as e:
    st.error("Error al cargar los archivos .pkl. Asegúrate de tener 'modelo_credit_scoring.pkl' y 'scaler.pkl' en el mismo directorio.")

# Formulario para los datos del solicitante
st.subheader("Datos del Solicitante")

col1, col2, col3 = st.columns(3)

with col1:
    seniority = st.number_input("Antigüedad laboral (años)", min_value=0, max_value=50, value=5)
    home = st.selectbox("Tipo de vivienda (Home)", options=[1, 2, 3, 4, 5, 6], help="Código de tipo de vivienda")
    time = st.number_input("Plazo del crédito (meses)", min_value=1, max_value=120, value=36)

with col2:
    age = st.number_input("Edad", min_value=18, max_value=100, value=30)
    expenses = st.number_input("Gastos mensuales ($)", min_value=0, value=400)
    income = st.number_input("Ingresos mensuales ($)", min_value=0, value=1500)

with col3:
    assets = st.number_input("Activos / Bienes ($)", min_value=0, value=5000)
    debt = st.number_input("Deudas actuales ($)", min_value=0, value=0)
    amount = st.number_input("Monto solicitado ($)", min_value=100, value=2000)

# Botón de evaluación
if st.button("Evaluar Solicitud", type="primary"):
    # 1. Empaquetar los datos del cliente
    datos_nuevo = [[seniority, home, time, age, expenses, income, assets, debt, amount]]
    
    # 2. Escalar datos usando el escalador cargado
    datos_escalados = scaler.transform(datos_nuevo)
    
    # 3. Realizar predicción y probabilidades
    prediccion = model.predict(datos_escalados)[0]
    probabilidades = model.predict_proba(datos_escalados)[0]

    # Obtener el porcentaje de certeza máximo de la predicción realizada
    confianza = max(probabilidades) * 100

    st.markdown("---")
    if prediccion == 1:
        st.success(f"✅ **Decisión: CRÉDITO APROBADO**\n\nConfianza del modelo: **{confianza:.1f}%**")
    else:
        st.error(f"❌ **Decisión: CRÉDITO RECHAZADO (Riesgo de Mora)**\n\nConfianza del modelo: **{confianza:.1f}%**")
