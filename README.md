# Challenge Telecom X - Parte 2: Predicción de Cancelación (Churn)

## 🎯 Objetivo del Proyecto

Este proyecto tiene como objetivo desarrollar modelos predictivos capaces de prever qué clientes de Telecom X tienen mayor probabilidad de cancelar sus servicios. La predicción temprana de la cancelación (churn) permite a la empresa implementar estrategias proactivas de retención, reduciendo la pérdida de clientes y mejorando la rentabilidad.

## 📁 Estructura del Proyecto

```
challenge 2/
│
├── datos_limpios_para_modelado.csv     # Datos preparados para modelado
├── preparar_datos_para_modelado.py     # Script de preparación de datos
├── Modelo_Prediccion_Churn.ipynb       # Notebook de análisis predictivo
├── TaskMaster.md                       # Instrucciones detalladas del desafío
├── README_Detallado.md                 # Este documento
└── README.md                           # README original
```

## 📊 Descripción del Dataset

El dataset incluye información detallada sobre clientes de Telecom X, como:

- **Servicios contratados**: Internet, líneas múltiples, respaldo en línea, protección de dispositivos, soporte técnico, TV streaming, películas streaming
- **Información demográfica**: Género, ciudadanía senior, pareja, dependientes
- **Información de cuenta**: Tipo de contrato, facturación sin papel, método de pago
- **Información financiera**: Cargos mensuales, cargos totales
- **Información de tenencia**: Tiempo de permanencia con la empresa
- **Variable objetivo**: Churn (1 = cliente que se fue, 0 = cliente que sigue)

## 🔧 Tecnologías y Librerías Utilizadas

- **Python 3.x**: Lenguaje de programación principal
- **Pandas**: Manipulación y análisis de datos
- **NumPy**: Operaciones numéricas
- **Scikit-learn**: Modelos de machine learning y evaluación
- **Matplotlib**: Visualización básica
- **Seaborn**: Visualizaciones estadísticas avanzadas
- **Jupyter Notebook**: Entorno de desarrollo interactivo

## 🚀 Proceso de Trabajo

### 1. Preparación de Datos

El script `preparar_datos_para_modelado.py` realiza las siguientes tareas:

- Carga de datos desde fuente original (JSON)
- Eliminación de columnas que no aportan valor (como ID del cliente)
- Conversión de variables categóricas a numéricas
- Manejo de valores faltantes
- Estandarización de variables numéricas
- Guardado de datos limpios en `datos_limpios_para_modelado.csv`

### 2. Análisis Exploratorio

- Distribución de la variable objetivo (Churn)
- Matriz de correlación entre variables
- Identificación de patrones y tendencias
- Visualización de relaciones clave

### 3. Modelado Predictivo

Se desarrollan al menos dos modelos diferentes:

1. **Modelo basado en árboles** (Random Forest):
   - No requiere normalización de datos
   - Robusto frente a valores atípicos
   - Proporciona importancia de variables

2. **Modelo lineal** (Regresión Logística):
   - Requiere normalización de datos
   - Interpretable y eficiente
   - Proporciona coeficientes de variables

### 4. Evaluación de Modelos

Los modelos se evalúan utilizando múltiples métricas:

- **Exactitud (Accuracy)**: Proporción de predicciones correctas
- **Precisión**: Proporción de predicciones positivas que son correctas
- **Recall**: Proporción de casos positivos correctamente identificados
- **F1-score**: Media armónica de precisión y recall
- **Curva ROC-AUC**: Evaluación del rendimiento en diferentes umbrales
- **Matriz de confusión**: Desglose de verdaderos/falsos positivos/negativos

## 📈 Resultados Esperados

- Modelos capaces de predecir la cancelación con una precisión significativa
- Identificación de los factores más influyentes en la cancelación
- Comparación del desempeño entre diferentes algoritmos
- Recomendaciones estratégicas basadas en los hallazgos

## 🧠 Estrategias de Retención Propuestas

Basado en el análisis predictivo, se proponen las siguientes estrategias:

1. **Programa de Retención Proactivo**: Identificar y contactar clientes de alto riesgo antes de que cancelen
2. **Ofertas Personalizadas**: Crear ofertas específicas basadas en el perfil del cliente y servicios contratados
3. **Mejora del Onboarding**: Implementar un proceso de bienvenida más robusto para nuevos clientes
4. **Fidelización mediante Bundles**: Incentivar la contratación de múltiples servicios para aumentar la retención
5. **Optimización de Precios**: Revisar y ajustar la estructura de precios para clientes con cargos mensuales altos

## 📦 Instrucciones de Instalación

1. **Clonar el repositorio**:
   ```bash
   git clone <url-del-repositorio>
   cd "challenge 2"
   ```

2. **Instalar dependencias**:
   ```bash
   pip install pandas numpy scikit-learn matplotlib seaborn jupyter
   ```

3. **Preparar los datos** (si es necesario repetir el proceso):
   ```bash
   python preparar_datos_para_modelado.py
   ```

4. **Ejecutar el análisis**:
   - Abrir `Modelo_Prediccion_Churn.ipynb` en Jupyter Notebook
   - Ejecutar todas las celdas para realizar el análisis completo

## 📝 Notas Importantes

- El archivo `datos_limpios_para_modelado.csv` ya contiene los datos preparados listos para el modelado
- El notebook incluye secciones para completar con los resultados específicos obtenidos
- Se recomienda experimentar con otros modelos y parámetros para mejorar el rendimiento
- Para datasets desbalanceados, se pueden aplicar técnicas como SMOTE para generar ejemplos sintéticos

## 📚 Referencias

- Documentación de Scikit-learn: https://scikit-learn.org/
- Documentación de Pandas: https://pandas.pydata.org/
- Documentación de Seaborn: https://seaborn.pydata.org/