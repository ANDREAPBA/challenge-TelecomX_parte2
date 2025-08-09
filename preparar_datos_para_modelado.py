import pandas as pd
import numpy as np
import requests
from sklearn.preprocessing import StandardScaler, LabelEncoder

# Cargar los datos desde la fuente original
url = "https://raw.githubusercontent.com/ingridcristh/challenge2-data-science-LATAM/refs/heads/main/TelecomX_Data.json"
response = requests.get(url)
df = response.json()
datos = pd.json_normalize(df, sep='_')

# Mostrar las primeras filas para entender la estructura
print("Primeras filas de los datos originales:")
print(datos.head())

# Identificar columnas que no aportan valor al análisis predictivo
# (como identificadores únicos)
columnas_a_eliminar = ['customerID']  # ID del cliente no es útil para la predicción

# Eliminar columnas que no aportan valor
datos_limpios = datos.drop(columns=columnas_a_eliminar, errors='ignore')

# Verificar si hay otras columnas que podrían no ser útiles
print("\nColumnas actuales:")
print(datos_limpios.columns.tolist())

# Convertir la columna 'Churn' a valores numéricos (0 para 'No', 1 para 'Yes')
if 'Churn' in datos_limpios.columns:
    datos_limpios['Churn'] = datos_limpios['Churn'].map({'No': 0, 'Yes': 1})

# Identificar columnas categóricas y numéricas
columnas_categoricas = datos_limpios.select_dtypes(include=['object']).columns.tolist()
columnas_numericas = datos_limpios.select_dtypes(include=['int64', 'float64']).columns.tolist()

print("\nColumnas categóricas:")
print(columnas_categoricas)
print("\nColumnas numéricas:")
print(columnas_numericas)

# Codificación de variables categóricas
# Usaremos LabelEncoder para convertir variables categóricas en numéricas
le = LabelEncoder()
for col in columnas_categoricas:
    if col != 'Churn':  # No queremos codificar la variable objetivo
        datos_limpios[col] = le.fit_transform(datos_limpios[col].astype(str))

# Manejo de valores faltantes (si los hay)
print("\nValores faltantes por columna:")
print(datos_limpios.isnull().sum())

# Si hay valores faltantes, los rellenamos con la media para numéricos o moda para categóricos
for col in datos_limpios.columns:
    if datos_limpios[col].isnull().sum() > 0:
        if datos_limpios[col].dtype in ['int64', 'float64']:
            datos_limpios[col].fillna(datos_limpios[col].mean(), inplace=True)
        else:
            datos_limpios[col].fillna(datos_limpios[col].mode()[0], inplace=True)

# Verificar que no hay valores faltantes
print("\nValores faltantes después del tratamiento:")
print(datos_limpios.isnull().sum())

# Estandarización de variables numéricas (opcional pero recomendado para algunos modelos)
# No estandarizaremos la variable objetivo 'Churn'
scaler = StandardScaler()
columnas_a_estandarizar = [col for col in columnas_numericas if col != 'Churn' and col in datos_limpios.columns]
datos_limpios[columnas_a_estandarizar] = scaler.fit_transform(datos_limpios[columnas_a_estandarizar])

# Guardar los datos limpios en un archivo CSV
datos_limpios.to_csv('datos_limpios_para_modelado.csv', index=False)

print("\nDatos limpios guardados en 'datos_limpios_para_modelado.csv'")
print("Dimensiones del dataset limpio:", datos_limpios.shape)
print("\nPrimeras filas del dataset limpio:")
print(datos_limpios.head())