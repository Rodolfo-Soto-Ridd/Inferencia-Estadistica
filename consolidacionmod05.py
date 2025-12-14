# Imagina que trabajas en una institución educativa interesada en evaluar si un nuevo programa 
# de tutoría mejora el rendimiento académico de los estudiantes. Para ello, se selecciona una muestra 
# de 30 estudiantes, divididos en dos grupos: 
# • Grupo A (15 estudiantes): Recibe el programa de tutoría. 
# • Grupo B (15 estudiantes): No recibe el programa (grupo de control). 
# Los resultados del rendimiento académico se miden mediante un examen estándar, donde las 
# calificaciones oscilan entre 0 y 100 puntos. Los datos obtenidos son los siguientes: 
import numpy as np
import matplotlib.pyplot as plt
grupo_a=np.array([85,90,78,88,92,80,86,89,84,87,91,82,83,85,88])
grupo_b=np.array([70,72,75,78,80,68,74,76,79,77,73,71,75,78,80])
print(f"\n",grupo_a,"\n")
print(f"\n",grupo_b,"\n")
# Objetivo: Evaluar la capacidad del estudiante para aplicar los conceptos aprendidos en las 
# sesiones previas, incluyendo el diseño de experimentos, cálculo de probabilidades, inferencia 
# estadística, pruebas de hipótesis y análisis de datos. 

# Diseño del Experimento (1 puntos) 
# • Explica brevemente cómo se podría mejorar el diseño del experimento para reducir posibles sesgos. 
# Respuesta:
# Para reducir los posibles sesgos en el diseño del experimento, se pueden tomar las siguientes medidas
# Aleatorizar: Es importante que los alumnos de ambos grupos (A y B) sean seleccionados de manera
# aleatoria, para evitar selecciones tendenciosas.
# Asignación Aletatoria a los Grupos: Dentro de los alumnos seleccionados aleatoriamente dentro de la
# población total de alumnos, su asignación a los grupos tambien debe asignarse de manera aleatoria.
# Homogeneidad de los factores de en la evaluación: Todos los factores que puedan afectar a la evaluación
# deben guiarse bajo la siguiente logica, todo lo que pueda ser controlado, que se controle; y todo lo
# que no pueda controlarse, se debe aleatorizar.
# Evaluadores: Los evaluadores deben estar cegados respecto a su evaluación tanto de los alumnos(as)
# del grupo A y B, para evitar sesgos de calificación.

# 2. Cálculo de Estadísticas Descriptivas (3 puntos) 
# • Calcula la media y la desviación estándar para ambos grupos. 
# • Representa los datos gráficamente (usando histogramas o diagramas de caja).
media_a=np.mean(grupo_a)
desviacion_a=np.std(grupo_a,ddof=1)
print(f"\nLa Media Muestral de las Calificaciones del Grupo A es de:{media_a:.2f}\n")
print(f"\nLa Desviación Muestral de las Calificaciones del Grupo A es de:{desviacion_a:.2f}\n")
media_b=np.mean(grupo_b)
desviacion_b=np.std(grupo_b,ddof=1)
print(f"\nLa Media Muestral de las Calificaciones del Grupo B es de:{media_b:.2f}\n")
print(f"\nLa Desviación Muestral de las Calificaciones del Grupo B es de:{desviacion_b:.2f}\n")
# Grafico de Histograma
plt.figure(figsize=(10,6))
plt.hist(grupo_a,bins=8, alpha=0.7,label="Grupo A (Tutoria)",color="blue")
plt.hist(grupo_b,bins=8, alpha=0.7,label="Grupo B (Control)",color="green")
plt.title("Distribución de Calificaciones")
plt.xlabel("Calificación")
plt.ylabel("Frecuencia")
plt.legend()
plt.show()
# Grafico de Boxplot
plt.figure(figsize=(8,6))
plt.boxplot([grupo_a, grupo_b], tick_labels=['Grupo A (Tutoría)', 'Grupo B (Control)'], patch_artist=True, 
            boxprops=dict(facecolor='skyblue', color='blue'),
            whiskerprops=dict(color='blue'),
            capprops=dict(color='blue'),
            flierprops=dict(markerfacecolor='red', marker='o', markersize=8))
plt.title('Distribución de Calificaciones - Boxplot')
plt.ylabel('Calificación')
plt.show()

# Prueba de Hipótesis (4 puntos) 
# • Plantea la hipótesis nula (H0) y alternativa (H1). 
# H0: No hay diferencia en el rendimiento académico entre los dos grupos. 
# H1: El grupo con tutoría tiene un mejor rendimiento académico. 
# • Realiza una prueba t para comparar las medias de ambos grupos. Usa un nivel de significancia (α=0.05). 
# • Interpreta el valor-p y decide si rechazas o no la hipótesis nula. 

# Respuesta
# Hipotesis Nula (H0): No hay diferencias significativas en el rendimiento academico entre los grupos
# H0: media_a = media_b
# Hipotesis Alternativa (H1): El grupo A (con tutoria) tiene un mejor rendimiento academico que el 
# grupo B (control)
# H1: media_a > media_b
# Esta es una prueba t de una cola, dado que solo se esta ponderando una mejor opción (grupo A) que
# el control (grupo B)
from scipy import stats
t_stat, p_valor = stats.ttest_ind(grupo_a, grupo_b, alternative="greater")
# Intervalo de Confianza (2 puntos) 
# • Calcula un intervalo de confianza del 95% para la diferencia de medias entre los dos grupos. 
# • Interpreta el resultado. 
dif_mean=media_a-media_b
print(f"\nLa diferencia de las medias entre el grupo A y B es de:{dif_mean:.2f}\n")
var_a=np.var(grupo_a,ddof=1)
var_b=np.var(grupo_b,ddof=1)
n_a=len(grupo_a)
n_b=len(grupo_b) 
se_dif=np.sqrt(var_a/n_a + var_b/n_b)
print(f"\nEl error estandar de la diferencia de medias entre el grupo A y B es de:{se_dif:.2f}\n")
ic_lower=dif_mean-1.96*se_dif
ic_upper=dif_mean+1.96*se_dif
print(f"El estadistico t es: {t_stat:.2f}")
print(f"el P-Valor es: {p_valor:.10f}")
print(f"El intervalor de confianza al 95% de las diferencia de las medias, oscila entre [{ic_lower:.2f}] y [{ic_upper:.2f}] unidades de calificación adicionales del grupo A, respecto al grupo B")
# Interpretación 1: Como el p-valor < alpha, se debe rechazar la hipotesis nula, lo que indica que hay 
# evidencia estadisticamente significativa para señalar que la media del grupo A (con tutoria) es 
# diferente y mayor que la media del grupo B (control) en cuanto a las calificaciones obtenidas por 
# ambos grupos.

# Interpretación 2: Se puede decir con un 95% de confianza que la diferencia de las medias oscila entre
# [8.03 - 13.57] unidades adicionales en la escala de calificaciones entre el grupo A y el grupo B