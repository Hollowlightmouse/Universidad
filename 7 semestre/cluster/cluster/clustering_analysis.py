"""
Script de Análisis de Clustering para data_base.xlsx
Este script aplica algoritmos de clustering (K-Means y Jerárquico) 
a los datos del archivo Excel, genera visualizaciones y realiza análisis.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score
from scipy.cluster.hierarchy import dendrogram, linkage
import warnings
warnings.filterwarnings('ignore')

# Configuración de estilo
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.size'] = 10

print("=" * 80)
print("ANÁLISIS DE CLUSTERING - data_base.xlsx")
print("=" * 80)

# ============================================================================
# 1. CARGA Y PREPROCESAMIENTO DE DATOS
# ============================================================================
print("\n[1/6] Cargando y preprocesando datos...")

# Cargar datos
df = pd.read_excel('C:/UNIMINUTO/4.ELECTIVA_FIA/data_base.xlsx')
print(f" Datos cargados: {df.shape[0]} filas, {df.shape[1]} columnas")

# Seleccionar características relevantes para clustering
# Excluimos identificadores únicos y columnas con demasiadas categorías
df_work = df.copy()

# Codificar variable ordinal: Valoracion
valoracion_map = {
    'Desempeño insatisfactorio': 0,
    'Desempeño Aceptable': 1,
    'Desempeño Bueno': 2,
    'Desempeño Excelente': 3,
    'No evaluada': -1
}
df_work['Valoracion_encoded'] = df_work['Valoracion'].map(valoracion_map)

# One-Hot Encoding para variables categóricas nominales
categorical_features = ['Tipo_Curso', 'Ubicación', 'Tipo', 'Momento']
df_encoded = pd.get_dummies(df_work, columns=categorical_features, prefix=categorical_features)

# Seleccionar características numéricas finales para clustering
numeric_features = ['Total_Alistamiento', 'Total_Ejecucion', 'Total_Curso', 'Valoracion_encoded']
encoded_cols = [col for col in df_encoded.columns if any(cat in col for cat in categorical_features)]
features_for_clustering = numeric_features + encoded_cols

X = df_encoded[features_for_clustering].values
feature_names = features_for_clustering

print(f"   ✓ Características seleccionadas: {len(feature_names)}")
print(f"   ✓ Dimensiones de datos para clustering: {X.shape}")

# Escalado de características
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
print("   ✓ Datos escalados con StandardScaler")

# ============================================================================
# 2. DETERMINACIÓN DEL NÚMERO ÓPTIMO DE CLUSTERS (MÉTODO DEL CODO)
# ============================================================================
print("\n[2/6] Determinando número óptimo de clusters...")

inertias = []
silhouette_scores = []
k_range = range(2, 11)

for k in k_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(X_scaled)
    inertias.append(kmeans.inertia_)
    silhouette_scores.append(silhouette_score(X_scaled, kmeans.labels_))

# Visualización del método del codo y silhouette score
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Método del codo
axes[0].plot(k_range, inertias, 'bo-', linewidth=2, markersize=8)
axes[0].set_xlabel('Número de Clusters (k)', fontweight='bold')
axes[0].set_ylabel('Inercia (Within-Cluster Sum of Squares)', fontweight='bold')
axes[0].set_title('Método del Codo para K-Means', fontweight='bold', fontsize=12)
axes[0].grid(True, alpha=0.3)

# Silhouette Score
axes[1].plot(k_range, silhouette_scores, 'ro-', linewidth=2, markersize=8)
axes[1].set_xlabel('Número de Clusters (k)', fontweight='bold')
axes[1].set_ylabel('Silhouette Score', fontweight='bold')
axes[1].set_title('Silhouette Score por Número de Clusters', fontweight='bold', fontsize=12)
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('C:/UNIMINUTO/4.ELECTIVA_FIA/Cluster/01_elbow_method.png', bbox_inches='tight')
print("   ✓ Gráfica guardada: 01_elbow_method.png")
plt.close()

# Determinar k óptimo basado en silhouette score
optimal_k = k_range[np.argmax(silhouette_scores)]
print(f"   ✓ Número óptimo de clusters sugerido: {optimal_k}")

# ============================================================================
# 3. APLICACIÓN DE K-MEANS
# ============================================================================
print(f"\n[3/6] Aplicando K-Means con k={optimal_k}...")

kmeans = KMeans(n_clusters=optimal_k, random_state=42, n_init=10)
kmeans_labels = kmeans.fit_predict(X_scaled)

# Agregar etiquetas al dataframe original
df_work['Cluster_KMeans'] = kmeans_labels

# Métricas de evaluación
silhouette_kmeans = silhouette_score(X_scaled, kmeans_labels)
davies_bouldin_kmeans = davies_bouldin_score(X_scaled, kmeans_labels)
calinski_harabasz_kmeans = calinski_harabasz_score(X_scaled, kmeans_labels)

print(f"   ✓ Silhouette Score: {silhouette_kmeans:.4f}")
print(f"   ✓ Davies-Bouldin Index: {davies_bouldin_kmeans:.4f}")
print(f"   ✓ Calinski-Harabasz Index: {calinski_harabasz_kmeans:.4f}")

# ============================================================================
# 4. APLICACIÓN DE CLUSTERING JERÁRQUICO
# ============================================================================
print(f"\n[4/6] Aplicando Clustering Jerárquico...")

# Clustering Jerárquico Aglomerativo
hierarchical = AgglomerativeClustering(n_clusters=optimal_k, linkage='ward')
hierarchical_labels = hierarchical.fit_predict(X_scaled)

df_work['Cluster_Hierarchical'] = hierarchical_labels

# Métricas de evaluación
silhouette_hier = silhouette_score(X_scaled, hierarchical_labels)
davies_bouldin_hier = davies_bouldin_score(X_scaled, hierarchical_labels)
calinski_harabasz_hier = calinski_harabasz_score(X_scaled, hierarchical_labels)

print(f"   ✓ Silhouette Score: {silhouette_hier:.4f}")
print(f"   ✓ Davies-Bouldin Index: {davies_bouldin_hier:.4f}")
print(f"   ✓ Calinski-Harabasz Index: {calinski_harabasz_hier:.4f}")

# Crear dendrograma
plt.figure(figsize=(15, 7))
# Usar una muestra para el dendrograma (para mejor visualización)
sample_size = min(100, X_scaled.shape[0])
sample_indices = np.random.choice(X_scaled.shape[0], sample_size, replace=False)
X_sample = X_scaled[sample_indices]

linked = linkage(X_sample, method='ward')
dendrogram(linked, orientation='top', distance_sort='descending', show_leaf_counts=True)
plt.title('Dendrograma de Clustering Jerárquico (Muestra de 100 observaciones)', 
          fontweight='bold', fontsize=14)
plt.xlabel('Índice de Muestra', fontweight='bold')
plt.ylabel('Distancia Euclidiana', fontweight='bold')
plt.tight_layout()
plt.savefig('C:/UNIMINUTO/4.ELECTIVA_FIA/Cluster/02_dendrogram.png', bbox_inches='tight')
print("   ✓ Dendrograma guardado: 02_dendrogram.png")
plt.close()

# ============================================================================
# 5. VISUALIZACIÓN CON PCA
# ============================================================================
print("\n[5/6] Generando visualizaciones con PCA...")

# Reducir dimensionalidad con PCA para visualización
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

print(f"   ✓ Varianza explicada por PC1: {pca.explained_variance_ratio_[0]:.2%}")
print(f"   ✓ Varianza explicada por PC2: {pca.explained_variance_ratio_[1]:.2%}")
print(f"   ✓ Varianza total explicada: {sum(pca.explained_variance_ratio_):.2%}")

# Visualización de clusters
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# K-Means
scatter1 = axes[0].scatter(X_pca[:, 0], X_pca[:, 1], c=kmeans_labels, 
                           cmap='viridis', alpha=0.6, edgecolors='black', linewidth=0.5)
axes[0].set_xlabel(f'PC1 ({pca.explained_variance_ratio_[0]:.1%} varianza)', fontweight='bold')
axes[0].set_ylabel(f'PC2 ({pca.explained_variance_ratio_[1]:.1%} varianza)', fontweight='bold')
axes[0].set_title(f'Clustering K-Means (k={optimal_k})', fontweight='bold', fontsize=12)
axes[0].grid(True, alpha=0.3)
plt.colorbar(scatter1, ax=axes[0], label='Cluster')

# Clustering Jerárquico
scatter2 = axes[1].scatter(X_pca[:, 0], X_pca[:, 1], c=hierarchical_labels, 
                           cmap='viridis', alpha=0.6, edgecolors='black', linewidth=0.5)
axes[1].set_xlabel(f'PC1 ({pca.explained_variance_ratio_[0]:.1%} varianza)', fontweight='bold')
axes[1].set_ylabel(f'PC2 ({pca.explained_variance_ratio_[1]:.1%} varianza)', fontweight='bold')
axes[1].set_title(f'Clustering Jerárquico (k={optimal_k})', fontweight='bold', fontsize=12)
axes[1].grid(True, alpha=0.3)
plt.colorbar(scatter2, ax=axes[1], label='Cluster')

plt.tight_layout()
plt.savefig('C:/UNIMINUTO/4.ELECTIVA_FIA/Cluster/03_clusters_visualization.png', bbox_inches='tight')
print("   ✓ Visualización guardada: 03_clusters_visualization.png")
plt.close()

# ============================================================================
# 6. ANÁLISIS DE CARACTERÍSTICAS POR CLUSTER (K-MEANS)
# ============================================================================
print("\n[6/6] Generando análisis de características por cluster...")

# Análisis estadístico por cluster
cluster_analysis = df_work.groupby('Cluster_KMeans').agg({
    'Total_Curso': ['mean', 'std', 'count'],
    'Total_Alistamiento': ['mean', 'std'],
    'Total_Ejecucion': ['mean', 'std'],
    'Valoracion_encoded': ['mean', 'std']
}).round(2)

print("\n" + "=" * 80)
print("ESTADÍSTICAS POR CLUSTER (K-MEANS)")
print("=" * 80)
print(cluster_analysis)

# Guardar análisis en CSV
cluster_analysis.to_csv('C:/UNIMINUTO/4.ELECTIVA_FIA/Cluster/cluster_statistics.csv')
print("\n   ✓ Estadísticas guardadas: cluster_statistics.csv")

# Distribución de valoraciones por cluster
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Gráfico de barras: Valoración promedio por cluster
cluster_valoracion = df_work.groupby('Cluster_KMeans')['Valoracion_encoded'].mean().sort_values()
axes[0].barh(range(len(cluster_valoracion)), cluster_valoracion.values, color='steelblue')
axes[0].set_yticks(range(len(cluster_valoracion)))
axes[0].set_yticklabels([f'Cluster {i}' for i in cluster_valoracion.index])
axes[0].set_xlabel('Valoración Promedio (codificada)', fontweight='bold')
axes[0].set_title('Valoración Promedio por Cluster', fontweight='bold', fontsize=12)
axes[0].grid(axis='x', alpha=0.3)

# Gráfico de barras: Total_Curso promedio por cluster
cluster_total = df_work.groupby('Cluster_KMeans')['Total_Curso'].mean().sort_values()
axes[1].barh(range(len(cluster_total)), cluster_total.values, color='teal')
axes[1].set_yticks(range(len(cluster_total)))
axes[1].set_yticklabels([f'Cluster {i}' for i in cluster_total.index])
axes[1].set_xlabel('Total Curso Promedio', fontweight='bold')
axes[1].set_title('Total Curso Promedio por Cluster', fontweight='bold', fontsize=12)
axes[1].grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('C:/UNIMINUTO/4.ELECTIVA_FIA/Cluster/04_cluster_characteristics.png', bbox_inches='tight')
print("   ✓ Características guardadas: 04_cluster_characteristics.png")
plt.close()

# Distribución de clusters por Tipo_Curso
cluster_tipo_curso = pd.crosstab(df_work['Cluster_KMeans'], df_work['Tipo_Curso'], normalize='index') * 100
print("\n" + "=" * 80)
print("DISTRIBUCIÓN DE TIPO_CURSO POR CLUSTER (%)")
print("=" * 80)
print(cluster_tipo_curso.round(2))

# Visualización de distribución
fig, ax = plt.subplots(figsize=(10, 6))
cluster_tipo_curso.plot(kind='bar', ax=ax, color=['steelblue', 'coral'])
ax.set_xlabel('Cluster', fontweight='bold')
ax.set_ylabel('Porcentaje (%)', fontweight='bold')
ax.set_title('Distribución de Tipo de Curso por Cluster', fontweight='bold', fontsize=12)
ax.legend(title='Tipo Curso', fontsize=10)
ax.grid(axis='y', alpha=0.3)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('C:/UNIMINUTO/4.ELECTIVA_FIA/Cluster/05_tipo_curso_distribution.png', bbox_inches='tight')
print("   ✓ Distribución guardada: 05_tipo_curso_distribution.png")
plt.close()

# Guardar dataset con etiquetas de cluster
df_work.to_excel('C:/UNIMINUTO/4.ELECTIVA_FIA/Cluster/data_with_clusters.xlsx', index=False)
print("\n   ✓ Dataset con clusters guardado: data_with_clusters.xlsx")

# ============================================================================
# RESUMEN FINAL
# ============================================================================
print("\n" + "=" * 80)
print("RESUMEN DEL ANÁLISIS")
print("=" * 80)
print(f"\nNúmero óptimo de clusters: {optimal_k}")
print(f"\nMétricas de K-Means:")
print(f"  - Silhouette Score: {silhouette_kmeans:.4f} (rango: -1 a 1, mejor cerca de 1)")
print(f"  - Davies-Bouldin Index: {davies_bouldin_kmeans:.4f} (mejor cerca de 0)")
print(f"  - Calinski-Harabasz Index: {calinski_harabasz_kmeans:.4f} (mayor es mejor)")

print(f"\nMétricas de Clustering Jerárquico:")
print(f"  - Silhouette Score: {silhouette_hier:.4f}")
print(f"  - Davies-Bouldin Index: {davies_bouldin_hier:.4f}")
print(f"  - Calinski-Harabasz Index: {calinski_harabasz_hier:.4f}")

print("\nDistribución de observaciones por cluster (K-Means):")
print(df_work['Cluster_KMeans'].value_counts().sort_index())

print("\n" + "=" * 80)
print("ANÁLISIS COMPLETADO")
print("=" * 80)
print("\nTodos los archivos se han guardado en: C:/UNIMINUTO/4.ELECTIVA_FIA/Cluster/")
print("\nArchivos generados:")
print("  1. 01_elbow_method.png - Método del codo y Silhouette Score")
print("  2. 02_dendrogram.png - Dendrograma del clustering jerárquico")
print("  3. 03_clusters_visualization.png - Visualización de clusters con PCA")
print("  4. 04_cluster_characteristics.png - Características por cluster")
print("  5. 05_tipo_curso_distribution.png - Distribución de tipo de curso")
print("  6. cluster_statistics.csv - Estadísticas detalladas por cluster")
print("  7. data_with_clusters.xlsx - Dataset original con etiquetas de cluster")
print("=" * 80)
