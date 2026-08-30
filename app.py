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
