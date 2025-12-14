# El administrador de una biblioteca quiere determinar si el número promedio de libros prestados 
# por usuario al mes es diferente de 5 (el promedio histórico). Para ello, selecciona una muestra 
# aleatoria de 30 usuarios y registra los siguientes datos sobre el número de libros prestados:

import pandas as pd
import numpy as np

libros_prestados=[6,4,5,7,3,6,8,4,5,6,7,5,4,6,5,7,6,4,5,8,5,6,4,7,5,6,4,5,7,6]
alpha=0.05 # Nivel de Significancia
n=len(libros_prestados)
print(f"\nCantidad de libros de la muestra:{n}\n")
# 1. Formular la Hipotesis (H0 y H1)
# Hipotesis Nula (H0): media=5
# Hipotesis Alternativa (H1): media!=5 ; prueba de dos colas, dado que puede ser más o menos.

# 2. Calcular la media muestral (X) y la desviación estandar muestral
# • Usar fórmulas para calcular la media y la desviación estándar.
# Cálculo de la Media Muestral
media_muestral=np.mean(libros_prestados)
# Cálculo de la Desviación Estandar Muestral
desviacion_muestral=np.std(libros_prestados,ddof=1)
print(f"\nMedia Muestral(X):{media_muestral:.4f}\n")
print(f"\nDesviación Muestral(X):{desviacion_muestral:.4f}\n")

# 3. Calcular el estadístico de prueba (t) (2 puntos): 
# • Usar la fórmula para el estadístico t cuando la desviación estándar poblacional es desconocida: 
# dato:
# mu_0 = 5 --> Promedio Historico (Hipotesis Nula)
mu_0=5
# Cálculo de Estadistico t
t_estadistico=(media_muestral-mu_0)/(desviacion_muestral/np.sqrt(n))
print(f"\nEstadistico t:{t_estadistico:.4f}\n")

# 4. Determinar el valor-p (2 puntos): 
# • Usar tablas de distribución t o software (Python) para calcular el valor-p para una prueba 
# bilateral.
from scipy import stats
df=n-1
p_valor=2*(1-stats.t.cdf(np.abs(t_estadistico),df)) 
print(f"\nP-Valor:{p_valor:.4f}\n")

# 5.Tomar una decisión basada en el valor-p y el nivel de significancia (α) (1 punto): 
# • Comparar el valor-p con α=0.05. 
# • Decidir si se rechaza o no se rechaza H0. 
# Criterios
# si p_valor <= alpha, se rechazará la hipotesis nula (H0)
# si p_valor >= alpha, se aceptará la hipotesis nula (H0)
# alpha = 0.05
if p_valor <= alpha:
    print(f"\nSe rechaza H0: Hay suficiente evidencia para afirmar que el promedio de libros prestados es diferente del promedio historico de 5 libros mensuales\n")
else:
    print(f"\nSe acepta H0: No hay suficiente evidencia para afirmar que el promedio de libros prestados es diferente del promedio historico dede 5 libros mensuales\n")

# 6. Interpretar los resultados en el contexto del problema (2 puntos): 
# • Explicar la decisión en términos del número de libros prestados en la biblioteca. 
# Si se rechaza H0, se puede concluir que hay suficiente evidencia para afirmar que el numero promedio
# de libros prestados ha cambiado con respecto al valor historico de 5 libros mensuales.
# Si se acepta H0, se puede concluir que no hay suficiente evidencia para afirmar que el promedio de
# libros prestados ha cambiado, ergo, se puede decir que el promedio sigue siendo 5 libros mensuales 