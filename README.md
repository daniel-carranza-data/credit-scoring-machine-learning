# 📊 Credit Scoring Predictivo con Machine Learning

Este repositorio contiene la implementación end-to-end de un modelo de riesgo crediticio para predecir el impago (*default*) en préstamos de consumo.

## 📈 Resumen de Resultados

Se evaluaron múltiples enfoques de aprendizaje automático, siendo **Random Forest con balanceo de clases** el de mejor desempeño general:

| Modelo | Configuración | Exactitud (Accuracy) |
| :--- | :--- | :--- |
| Regresión Logística Base | Sin escalamiento | 69.47% |
| Regresión Logística Escala | StandardScaler | 71.16% |
| Random Forest Standard | 100 estimadores | 74.19% |
| **Random Forest Balanceado** | **Class Weight Balanced** | **75.53%** |

## 🔑 Variables Clave (Feature Importance)

El **73.86%** del peso de la decisión está concentrado en 4 atributos principales:

* **Age (Edad):** 20.77%
* **Seniority (Antigüedad Laboral):** 19.33%
* **Amount (Monto del Préstamo):** 18.21%
* **Income (Ingreso Mensual):** 15.55%

## 🛠️ Tecnologías Utilizadas
* Python (Pandas, NumPy, Scikit-Learn)
* Google Colab & WeasyPrint (Generación de reportes PDF)

---
*Para ver el análisis de sensibilidad y la estrategia de revisión manual para casos limítrofes, consulte el archivo PDF del reporte técnico adjunto en este repositorio.*
