# Prueba Z
from scipy.stats import norm
# datos
media_muestral=48000
media_hipotesis=50000
error_estandar=1000
alpha=0.05              # nivel de significancia

# estadistico z
z=(media_muestral-media_hipotesis)/error_estandar
print(f"\nEstadistico Z:{z:.2f}")

# p-valor (prueba bilateral)
p_valor=2*norm.cdf(z) if z < 0 else 2*(1-norm.cdf(z))
print(f"\nP-valor:{p_valor:.4f}")

# decisión
if p_valor < alpha:
    print("\nSe rechaza la hipotesis nula\n")
else:
    print("\nNo se puede rechazar la hipotesis nula")

# Prueba t - student
from scipy.stats import ttest_1samp
import numpy as np
ingresos=np.random.normal(loc=48000, scale=10000, size=500)
media_muestral2=np.mean(ingresos)
n=len(ingresos)
error_estandar2=np.std(ingresos,ddof=1)/np.sqrt(n)
z_critico=norm.ppf(0.975) # valor critico z para el 95% de confianza (2 colas)
limite_inferior=media_muestral2-z_critico*error_estandar2
limite_superior=media_muestral2+z_critico*error_estandar2
print(f"\nIntervalo de confianza (95%): [{limite_inferior:.2f}, {limite_superior:.2f}]\n")
# Hipotesis nula
mu_0=50000
# Prueba de Hipotesis
t_stats, p_valor2=ttest_1samp(ingresos, mu_0)
# Resultados
print(f"\nEstadistico t:{t_stats:.2f}")
print(f"\nP-Valor:{p_valor2:.8f}")
if p_valor2 < 0.05:
    print("\nSe rechaza la hipotesis nula (el ingreso promedio no es igual a 50.000).\n")
else:
    print("\nNo se rechaza la hipotesis nula (el ingreso promedio podría ser igual a 50.000).\n")

# Simulación de Múltiples Muestras
import matplotlib.pyplot as plt
num_simulaciones=1000
medias_muestrales=[]
for _ in range(num_simulaciones):
    muestra = np.random.normal(loc=48000, scale=10000, size=500)    # muestra simulada
    medias_muestrales.append(np.mean(muestra))
# Grafico de la Distribución Muestral
plt.figure(figsize=(10,6))
plt.hist(medias_muestrales, bins=30, color="skyblue", edgecolor="black", density=True, label="Distribución Muestral")
x=np.linspace(min(medias_muestrales), max(medias_muestrales), 100)
plt.plot(x, norm.pdf(x,loc=48000, scale=10000/np.sqrt(500)),color="red", label="Distribución Normal Aproximada")
plt.title("Distribución Muestral de Medias")
plt.xlabel("Media Muestral")
plt.ylabel("Densidad")
plt.legend()
plt.grid()
plt.show()

# Estimación de Proporciones
# Datos de la Muestra
n2=300
p_hat = 120/n2
# Paso 1: Calcular el Error estandar
error_estandar3=np.sqrt(p_hat*(1-p_hat/n2))
# Paso 2. Construir el intervalo de confianza
z_critico2=norm.ppf(0.975)
li=p_hat-z_critico2*error_estandar3
ls=p_hat+z_critico2*error_estandar3
print(f"\nProporción Muestral:{p_hat:.2f}")
print(f"\nIntervalo de Confianza (95%):[{li:.2f}, {ls:.2f}]")