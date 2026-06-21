import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix

# ============================================================================
# PASO 0: Carga de Datos y Definición de Variables
# ============================================================================

# Nombre de tu archivo CSV
FILE_PATH = 'flota_vinculada_20250916_limpio.csv'

try:
    df = pd.read_csv(FILE_PATH)
except FileNotFoundError:
    print(f"Error: Archivo no encontrado en la ruta: {FILE_PATH}")
    exit()

# Definición del mapeo para la Variable Objetivo (Y)
# NOTA: Usaremos este mapeo para convertir la variable 'Estado' a numérica
Estado_map = {
    'Estandar': 0,
    'Excelente': 1,
    'Buen estado': 2,
    'Necesita cambio': 3,  # Separamos los estados en clases distintas
    'Critico': 4           # para el modelo de clasificación.
}

# Invertimos el mapeo para la visualización de resultados
Estado_map_inv = {v: k for k, v in Estado_map.items()}

# ============================================================================
# PASO 1: Preparación de la Variable Objetivo (Y)
# ============================================================================

# Aseguramos que la columna 'Estado' exista y tenga valores a mapear
if 'Estado' not in df.columns:
    print("Error: La columna 'Estado' no se encuentra en el DataFrame.")
    exit()

# Aplicar el mapeo al estado y manejar valores no mapeados (si los hay)
df['Estado_encoded'] = df['Estado'].map(Estado_map)

# Eliminar filas donde el estado no fue mapeado (NaN), si aplica
df.dropna(subset=['Estado_encoded'], inplace=True)

# La Variable Objetivo (Y) debe ser de tipo entero
Y = df['Estado_encoded'].astype(int)


# ============================================================================
# PASO 2: Selección y Definición de Características (X)
# ============================================================================

# Características (X) que consideras relevantes para PREDECIR el Estado (Y)
# Basado en tu lista de encabezados:
numerical_features = ['edad']
# 'fase' puede ser tratada como categórica si no hay un orden claro
categorical_features = [
    'concesionario_operacion', 'zona', 'fase', 'componente', 
    'combustible', 'modelo', 'accesible', 'descripcion_nivel_emision', 
    'descripcion_tipo'
]

# Variables a ignorar (Identificadores, Fechas, ya procesadas, etc.)
# 'estatus_vinculacion' y 'descripcion_estado_vinculacion' podrían ser redundantes 
# o causar data leakage si son muy similares a 'Estado'. Las excluimos inicialmente.
# Las columnas 'Estado' y 'Estado_encoded' también se excluyen.
all_features = numerical_features + categorical_features
X = df[all_features]


# ============================================================================
# PASO 3: Preprocesamiento de X (Pipeline)
# ============================================================================

# 1. Pipeline para variables numéricas: solo escalado (StandardScaler)
numeric_transformer = Pipeline(steps=[
    ('scaler', StandardScaler())
])

# 2. Pipeline para variables categóricas: codificación (OneHotEncoder)
categorical_transformer = Pipeline(steps=[
    # handle_unknown='ignore' previene errores si aparecen nuevas categorías 
    # en el set de prueba que no estaban en el set de entrenamiento
    ('onehot', OneHotEncoder(handle_unknown='ignore')) 
])

# Combinar los transformadores
preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numerical_features),
        ('cat', categorical_transformer, categorical_features)
    ],
    # Si alguna columna no se incluye en numeric_features o categorical_features, 
    # se ignora (lo que queremos).
    remainder='drop' 
)

# ============================================================================
# PASO 4: División de Datos y Definición del Modelo
# ============================================================================

# Dividir los datos en conjuntos de entrenamiento y prueba (80/20)
X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, 
    test_size=0.2, 
    random_state=42,
    stratify=Y # Asegura que la proporción de clases de 'Y' sea la misma en train y test
)

# Crear el Pipeline final: Preprocesamiento + Modelo
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
])

# ============================================================================
# PASO 5: Entrenamiento y Evaluación
# ============================================================================

print("Iniciando entrenamiento del modelo...")
model.fit(X_train, Y_train)
print("Entrenamiento finalizado.")

# Predicción en el conjunto de prueba
Y_pred = model.predict(X_test)

# Mapear las etiquetas predichas y reales de vuelta a nombres de estado
Y_test_labels = Y_test.map(Estado_map_inv)
Y_pred_labels = pd.Series(Y_pred).map(Estado_map_inv)

# Evaluación del modelo
print("\n" + "="*50)
print("             REPORTE DE CLASIFICACIÓN")
print("="*50)
print(classification_report(Y_test_labels, Y_pred_labels))

print("\n" + "="*50)
print("             MATRIZ DE CONFUSIÓN")
print("="*50)
print(pd.DataFrame(confusion_matrix(Y_test_labels, Y_pred_labels), 
                   index=Estado_map.keys(), 
                   columns=Estado_map.keys()))