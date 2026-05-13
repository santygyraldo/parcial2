
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Configuración
plt.style.use('seaborn-v0_8-darkgrid')
BASE_PATH = Path(r'c:\Users\asus\Downloads\parcial 2')


print("DATA WRANGLING Y EDA - CALIDAD DE VINO")


# 1. CARGA Y LIMPIEZA DE DATOS

print("\n[1] CARGA Y LIMPIEZA DE DATOS")

# Cargar datasets
df_white = pd.read_csv(BASE_PATH / 'winequality-white.csv', sep=';')
df_red = pd.read_csv(BASE_PATH / 'winequality-red.csv', sep=';')

# Convertir alcohol a numérico
df_white['alcohol'] = pd.to_numeric(df_white['alcohol'], errors='coerce')
df_red['alcohol'] = pd.to_numeric(df_red['alcohol'], errors='coerce')

# Eliminar duplicados
df_white = df_white.drop_duplicates()
df_red = df_red.drop_duplicates()

print(f"Vino blanco: {len(df_white)} registros")
print(f"Vino tinto: {len(df_red)} registros")

# Agregar tipo de vino
df_white['wine_type'] = 'white'
df_red['wine_type'] = 'red'

# Combinar datasets
df = pd.concat([df_white, df_red], ignore_index=True)
print(f"Dataset combinado: {len(df)} registros")


# 2. ANÁLISIS DE 4 VARIABLES

print("\n[2] ANÁLISIS EXPLORATORIO DE DATOS")

# Crear directorio para gráficos
viz_path = BASE_PATH / 'visualizations'
viz_path.mkdir(exist_ok=True)


# VARIABLE 1: TIPO DE VINO

print("\n--- VARIABLE 1: TIPO DE VINO ---")
print(df['wine_type'].value_counts())
print(df['wine_type'].value_counts(normalize=True) * 100)

# Gráfico
plt.figure(figsize=(8, 5))
df['wine_type'].value_counts().plot(kind='bar', color=['#4ecdc4', '#ff6b6b'])
plt.title('Distribución de Tipos de Vino')
plt.ylabel('Cantidad')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(viz_path / '01_wine_type.png')
plt.close()


# VARIABLE 2: ALCOHOL

print("\n--- VARIABLE 2: ALCOHOL ---")
print("Estadísticas generales:")
print(df['alcohol'].describe())
print("\nPor tipo de vino:")
print(df.groupby('wine_type')['alcohol'].describe())

# Gráficos
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histograma
df['alcohol'].hist(bins=30, ax=axes[0], color='skyblue', edgecolor='black')
axes[0].set_title('Distribución de Alcohol')
axes[0].set_xlabel('Alcohol (%)')
axes[0].set_ylabel('Frecuencia')

# Boxplot por tipo
df.boxplot(column='alcohol', by='wine_type', ax=axes[1])
axes[1].set_title('Alcohol por Tipo de Vino')
axes[1].set_xlabel('Tipo de Vino')
axes[1].set_ylabel('Alcohol (%)')

plt.suptitle('')
plt.tight_layout()
plt.savefig(viz_path / '02_alcohol.png')
plt.close()


# VARIABLE 3: CALIDAD

print("\n--- VARIABLE 3: CALIDAD ---")
print("Distribución de calidad:")
print(df['quality'].value_counts().sort_index())
print("\nPor tipo de vino:")
print(df.groupby('wine_type')['quality'].describe())

# Gráficos
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Gráfico de barras
df['quality'].value_counts().sort_index().plot(kind='bar', ax=axes[0], color='steelblue')
axes[0].set_title('Distribución de Calidad')
axes[0].set_xlabel('Calidad')
axes[0].set_ylabel('Cantidad')
axes[0].set_xticklabels(df['quality'].value_counts().sort_index().index, rotation=0)

# Boxplot por tipo
df.boxplot(column='quality', by='wine_type', ax=axes[1])
axes[1].set_title('Calidad por Tipo de Vino')
axes[1].set_xlabel('Tipo de Vino')
axes[1].set_ylabel('Calidad')

plt.suptitle('')
plt.tight_layout()
plt.savefig(viz_path / '03_quality.png')
plt.close()


# VARIABLE 4: pH

print("\n--- VARIABLE 4: pH ---")
print("Estadísticas generales:")
print(df['pH'].describe())
print("\nPor tipo de vino:")
print(df.groupby('wine_type')['pH'].describe())

# Gráficos
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histograma
df['pH'].hist(bins=30, ax=axes[0], color='lightgreen', edgecolor='black')
axes[0].set_title('Distribución de pH')
axes[0].set_xlabel('pH')
axes[0].set_ylabel('Frecuencia')

# Boxplot por tipo
df.boxplot(column='pH', by='wine_type', ax=axes[1])
axes[1].set_title('pH por Tipo de Vino')
axes[1].set_xlabel('Tipo de Vino')
axes[1].set_ylabel('pH')

plt.suptitle('')
plt.tight_layout()
plt.savefig(viz_path / '04_ph.png')
plt.close()


# 3. ANÁLISIS DE CORRELACIONES

print("\n[3] ANÁLISIS DE CORRELACIONES")

# Correlaciones principales
corr_alc_qual = df['alcohol'].corr(df['quality'])
corr_ph_qual = df['pH'].corr(df['quality'])

print(f"Correlación Alcohol-Calidad: {corr_alc_qual:.4f}")
print(f"Correlación pH-Calidad: {corr_ph_qual:.4f}")

# Matriz de correlación
plt.figure(figsize=(10, 8))
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
correlation_matrix = df[numeric_cols].corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, fmt='.2f')
plt.title('Matriz de Correlación')
plt.tight_layout()
plt.savefig(viz_path / '05_correlation_matrix.png')
plt.close()


# 4. GUARDAR DATASET LIMPIO

print("\n[4] GUARDAR DATASET LIMPIO")

output_path = BASE_PATH / 'wine_quality_clean.csv'
df.to_csv(output_path, index=False, sep=';')
print(f"Dataset guardado en: {output_path}")

print("\n" + "=" * 60)
print("PROCESO COMPLETADO")
print(f"\nTotal registros: {len(df)}")
print(f"Total columnas: {len(df.columns)}")
print(f"Gráficos guardados en: {viz_path}")
