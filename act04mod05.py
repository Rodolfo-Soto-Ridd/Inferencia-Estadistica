import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import expon,norm
# parametros
n=30
num_simulaciones = 10000
poblacion=expon(scale=1)
# simular medias muestrales
medias_muestrales=[np.mean(poblacion.rvs(n)) for _ in range(num_simulaciones)]
# grafico
plt.figure(figsize=(10,6))
plt.hist(medias_muestrales,bins=30,density=True, color="skyblue", edgecolor="black", label="Distribución de medias muestrales")
x=np.linspace(min(medias_muestrales),max(medias_muestrales),100)
plt.plot(x,norm.pdf(x,loc=np.mean(medias_muestrales), scale=np.std(medias_muestrales)),color="red",label="Distribución normal ajustada")
plt.title("Teorema del Limite Central: Convergencia hacia la normalidad")
plt.xlabel("Media muestral")
plt.ylabel("Densidad")
plt.legend()
plt.grid()
plt.show()
#-----------------------------
# Parametros de la Población
np.random.seed(42)
# Distribución exponencial (no normal)
poblacion2=np.random.exponential(scale=10, size=100000)
# Tamaño de la muestra
n2=200
num_simulaciones2= 1000
# Simular multiples muestras y calcular sus medias
medias_muestrales2=[np.mean(np.random.choice(poblacion2, size=n2)) for _ in range(num_simulaciones2)]
# Graficos
plt.figure(figsize=(15,5))
# Distribución de la poblacion
plt.subplot(1,3,1)
plt.hist(poblacion2, bins=50,color="blue", alpha=0.7, edgecolor="black")
plt.title("Distribución de la Población")
plt.xlabel("Ingresos")
plt.ylabel("Frecuencia")
# Distribución de una Muestra
muestra=np.random.choice(poblacion2, size=n2)
plt.subplot(1,3,2)
plt.hist(muestra, bins=20,color="green", alpha=0.7, edgecolor="black")
plt.title("Distribución de la Muestra")
plt.xlabel("Ingresos")
plt.ylabel("Frecuencia")
# Distribución Muestral
plt.subplot(1,3,3)
plt.hist(medias_muestrales2, bins=30,color="orange", alpha=0.7, edgecolor="black")
plt.title("Distribución Muestral")
plt.xlabel("Medias Muestrales")
plt.ylabel("Frecuencia")
plt.tight_layout()
plt.show()

# Parametros
mu=50       # media poblacional
sigma=10    # desviacion estandar poblacional
n=36        # tamaño de la muestra
x_bar=52    # valor de la media muestral
# Paso 1: Calcular el error estandar
error_estandar=sigma/np.sqrt(n)
# Paso 2. Convertir a z
z=(x_bar-mu)/error_estandar
# Paso 3. Calcular la probabilidad
prob=1-norm.cdf(z)
print(f"Error Estandar: {error_estandar:.2f}")
print(f"Valor z: {z:.2f}")
print(f"P(X>52): {prob:.2f} ({prob*100:.2f}%)")

import math
# Parametros
p=0.40      # Proporcion poblacional
n= 100      # Tamaño de la muestra
p_hat=0.45  # Proporcion muestral deseada
# Paso 1. Calcular el error estandar (SE)
error_estandar2=math.sqrt((p*(1-p))/n)
# Paso 2. Convertir a puntuacion z
z2=(p_hat - p)/error_estandar2
# Paso 3. Calcular la probabilidad P(p>0.45)
prob2=1-norm.cdf(z)
print(f"\nError Estandar: {error_estandar2:.2f}")
print(f"Valor z: {z2:.2f}")
print(f"P(X>52): {prob2:.2f} ({prob2*100:.2f}%)")