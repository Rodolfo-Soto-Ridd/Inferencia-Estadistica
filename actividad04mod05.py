# 1. Conceptos básicos de distribución muestral (2 puntos)
# • Explica con tus propias palabras qué es la distribución muestral y en qué se diferencia
# de la distribución de la población y la distribución de una muestra.

# Respuesta:
# La distribución muestral, es la distribución que se construye a partir de un grupo de muestras.
# Por otro lado, la distribución de una población corresponde a todos los valores posibles de una 
# variable independiente cualquiera en toda una población, por ultimo, una distribución de una muestra,
# es la descripción de una variable en una muestra especifica extraida de una población

# 2. Ley de los grandes números (2 puntos)
# • Se lanza una moneda equilibrada 10 veces y se obtiene cara en 7 de ellas.
# • Explica si este resultado contradice la ley de los grandes números.

# Respuesta: No la contradice, solo que a muestras muy pequeñas, se pueden generar desviaciones
# muy grandes respecto a las tendencias sobre tamaños de muestras que tienden hacia el infinito, donde
# claramente no hay grandes desviaciones entre los estadisticos a analizar.

# 3. Teorema del límite central (3 puntos)
# • Se sabe que el tiempo promedio de espera en una fila de banco sigue una distribución
# uniforme entre 5 y 15 minutos. Se toma una muestra aleatoria de 36 clientes.
# • Explica por qué el teorema del límite central es útil en este caso.
# • Calcula la media y la desviación estándar de la distribución muestral de la media.
import numpy as np
# Parámetros de la distribución uniforme
a, b = 5, 15  # Limites de la distribución uniforme
n = 36        # Tamaño de la muestra

# Media y desviación estándar de la distribución uniforme
mu_poblacion = (a + b) / 2
sigma_poblacion = np.sqrt(((b - a)**2) / 12)

# Media y desviación estándar de la distribución muestral
mu_muestral = mu_poblacion
sigma_muestral = sigma_poblacion / np.sqrt(n)

print(f"\nMedia de la población: {mu_poblacion:.2f}")
print(f"\nDesviación estándar de la población: {sigma_poblacion:.2f}")
print(f"\nMedia de la distribución muestral: {mu_muestral:.2f}")
print(f"\nDesviación estándar de la distribución muestral: {sigma_muestral:.2f}")

# 4. Cálculo de probabilidades con la distribución muestral (3 puntos)
# • La duración de una llamada telefónica en una empresa sigue una distribución normal
# con una media de 8 minutos y una desviación estándar de 2 minutos. Se selecciona una
# muestra aleatoria de 25 llamadas.
# • Calcula la probabilidad de que el tiempo promedio de duración de la muestra sea menor
# a 7.5 minutos.

from scipy.stats import norm

# Parámetros de la distribución normal
mu = 8          # Media de la población
sigma = 2       # Desviación estándar de la población
n = 25          # Tamaño de la muestra
X = 7.5         # Tiempo promedio que queremos calcular la probabilidad

# Error estándar de la media muestral
error_estandar = sigma / np.sqrt(n)

# Calculamos el valor Z
Z = (X - mu) / error_estandar

# Calculamos la probabilidad acumulada para el valor Z
probabilidad = norm.cdf(Z)

print(f"\nValor Z: {Z:.2f}")
print(f"\nProbabilidad de que el tiempo promedio sea menor a {X} minutos: {probabilidad:.2f}")