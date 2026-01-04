import pandas as pd
from ydata_profiling import ProfileReport
import seaborn as sns
import matplotlib.pyplot as plt

# Cargar el archivo CSV
file_path = ('C:/Users/rafit/OneDrive/Escritorio/CODIGOS-VSC/OctavoSemestre/SistemasInteligentes/Docs/Saber11_ProfesionalSaber11.csv')
df = pd.read_csv(file_path)

def generarinforme():
    # Generar el informe
    profile = ProfileReport(df, title="Análisis de Datos del Workshop", explorative=True)

    # Guardar el informe como archivo HTML
    profile.to_file("informe_datos_workshop.html")

    print("Informe generado: 'informe_datos_workshop.html'")


def ModaMediaMediana():

    # Excluir una o varias columnas del DataFrame
    columnas_excluir = ['Estudiante','Profesional']  # Reemplazar con el nombre de la columna
    df_filtrado = df.drop(columns=columnas_excluir)

    # Cálculo de medidas estadísticas
    media = df_filtrado.mean(numeric_only=True)      # Media de columnas numéricas
    mediana = df_filtrado.median(numeric_only=True)  # Mediana de columnas numéricas
    moda = df_filtrado.mode().iloc[0]                # Moda de todas las columnas

    # Mostrar resultados
    print("Media:\n", media)
    print("\nMediana:\n", mediana)
    print("\nModa:\n", moda)

def MedidasDeDispersion():

    # Excluir una o varias columnas del DataFrame
    columnas_excluir = ['Estudiante','Profesional']  # Reemplazar con el nombre de la columna
    df_filtrado = df.drop(columns=columnas_excluir)

    # Calcular medidas de dispersión
    desviacion_estandar = df_filtrado.std(numeric_only=True)   # Desviación estándar
    varianza = df_filtrado.var(numeric_only=True)              # Varianza
    rango = df_filtrado.max(numeric_only=True) - df_filtrado.min(numeric_only=True)  # Rango

    print("Desviacion estandar:\n", desviacion_estandar)
    print("\nVarianza:\n", varianza)
    print("\nRango:\n", rango)

def MedidasDePosicion():

    # Excluir una o varias columnas del DataFrame
    columnas_excluir = ['Estudiante','Profesional']  # Reemplazar con el nombre de la columna
    df_filtrado = df.drop(columns=columnas_excluir)

    # Cuartiles (25%, 50%, 75%)
    cuartiles = pd.DataFrame(df_filtrado.quantile([0.25, 0.5, 0.75, 1], numeric_only=True)).round(2)
    # Deciles (10%, 20%, ..., 90%)
    deciles = pd.DataFrame(df_filtrado.quantile([i / 10 for i in range(1, 10)], numeric_only=True)).round(2)
    # Percentiles específicos (5%, 95%)
    percentiles = pd.DataFrame(df_filtrado.quantile([0.05, 0.95], numeric_only=True)).round(2)

    # Mostrar resultados
    print("Cuartiles:\n", cuartiles)
    print("\nDeciles:\n", deciles)
    print("\nPercentiles (5% y 95%):\n", percentiles)

    cuartiles.to_csv("cuartiles.csv", index=True)
    deciles.to_csv("deciles.csv", index=True)
    percentiles.to_csv("percentiles.csv", index=True)


def MatrizCovarianza():

    # Excluir una o varias columnas del DataFrame
    columnas_excluir = ['Estudiante','Profesional']  # Reemplazar con el nombre de la columna
    df_filtrado = df.drop(columns=columnas_excluir)

    # Generar la matriz de covarianza
    matriz_covarianza = df_filtrado.cov(numeric_only=True)
    '''
    # Mostrar la matriz
    print("Matriz de Covarianza:\n", matriz_covarianza)

    # Guardar la matriz en un archivo CSV
    matriz_covarianza.to_csv("matriz_covarianza.csv", index=True)

    print("\nMatriz de covarianza guardada como 'matriz_covarianza.csv'")
    '''

    plt.figure(figsize=(10, 8))
    sns.heatmap(matriz_covarianza, annot=True, cmap="Blues", fmt=".2f")
    plt.title("Matriz de Covarianza")
    plt.show()

def CovarianzaPearson():

    # Excluir una o varias columnas del DataFrame
    columnas_excluir = ['Estudiante','Profesional']  # Reemplazar con el nombre de la columna
    df_filtrado = df.drop(columns=columnas_excluir)

    # Generar la matriz de correlación de Pearson
    matriz_pearson = df_filtrado.corr(method='pearson', numeric_only=True)
    '''
    # Mostrar resultados
    print("Matriz de Correlación de Pearson:\n", matriz_pearson)

    # Guardar la matriz en un archivo CSV
    matriz_pearson.to_csv("matriz_correlacion_pearson.csv", index=True)
    print("\nMatriz guardada en 'matriz_correlacion_pearson.csv'")
    '''
    plt.figure(figsize=(10, 8))
    sns.heatmap(matriz_pearson, annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Matriz de Covarianza de Pearson")
    plt.show()

def Histogramas():

    # Excluir una o varias columnas del DataFrame
    columnas_excluir = ['Estudiante','Profesional']  # Reemplazar con el nombre de la columna
    df_filtrado = df.drop(columns=columnas_excluir)

    # Generar histogramas de las variables
    axes = df_filtrado.hist(figsize=(14, 12), bins=30, edgecolor='black')
    plt.suptitle("Histogramas de las variables")

    # Establecer el ylabel en cada subgráfico
    for ax in axes.flatten():
        ax.set_ylabel("Frecuencia")

    plt.show()



def Oblicuidad():

    # Excluir una o varias columnas del DataFrame
    columnas_excluir = ['Estudiante','Profesional']  # Reemplazar con el nombre de la columna
    df_filtrado = df.drop(columns=columnas_excluir)

    skewness = df_filtrado.skew()
    # Crear gráfico de barras
    plt.figure(figsize=(12, 6))

    # Subgráfico para oblicuidad
    plt.subplot(1, 2, 1)
    plt.bar(skewness.index, skewness, color='skyblue')
    plt.axhline(0, color='gray', linewidth=0.8)
    plt.title("Oblicuidad de las Variables")
    plt.xticks(rotation=45)
    plt.ylabel("Oblicuidad")

    plt.show()

    skewness.to_csv("oblicuidad.csv", index=True)
    '''
    # Configurar el gráfico
    plt.figure(figsize=(12, 6))
    plt.bar(skewness.index, skewness, color='skyblue', edgecolor='black')
    plt.axhline(0, color='gray', linestyle='--', linewidth=1)  # Línea en y=0 para referencia
    plt.xlabel("Variables")
    plt.ylabel("Oblicuidad (Skewness)")
    plt.title("Oblicuidad de las Variables")
    plt.xticks(rotation=45)  # Rotar etiquetas para mejor visualización
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    # Mostrar el gráfico
    plt.show()
    '''

def Curtosis():
    
    # Excluir una o varias columnas del DataFrame
    columnas_excluir = ['Estudiante','Profesional']  # Reemplazar con el nombre de la columna
    df_filtrado = df.drop(columns=columnas_excluir)

    kurtosis = df_filtrado.kurtosis()

    # Crear gráfico de barras
    plt.figure(figsize=(12, 6))

    # Subgráfico para curtosis
    plt.bar(kurtosis.index, kurtosis, color='lightgreen')
    plt.axhline(0, color='gray', linewidth=0.8)
    plt.title("Curtosis de las Variables")
    plt.xticks(rotation=45)
    plt.ylabel("Curtosis")

    plt.show()

    kurtosis.to_csv("curtosis.csv", index=True)


#ModaMediaMediana()
#MedidasDeDispersion()
#MedidasDePosicion()
#MatrizCovarianza()  
#CovarianzaPearson()
#Histogramas()
Oblicuidad()
Curtosis()