# 1. Una variable aleatoria, es una función que asigna un valor numérico a cada resultado 
# posible de un experimento aleatorio.
# a) Discreta.
# b) Continua
# c) Discreta
# d) Continua

#2. P(X=3)=5!/3!(5-3)!×〖0,25〗^3×(1-0,25)^(5-3)=120/(6×2)×0,015625×0,5625=0,087
from scipy.stats import binom
n=5
k=3
p=0.25
P=binom.pmf(k,n,p)
print(f"La probabilidad de acertar exactamente 3 preguntas:{P:.4f}")

# 3. Distribuciones continuas
u=1.7
s=0.08
z1=(1.65-u)/s
print(f"z1: {z1:.4f}")
z2=(1.75-u)/s
print(f"z2: {z2:.4f}")

# P1(z<=0.625) = 0.7341
# P2(z<=-0.625) = 1-0.7341 = 0.2659
# Pt(1.65 < x < 1.75) = 0.7341 - 0.2659 = 0.4682

from scipy.stats import norm
x1=1.65
x2=1.75
Prob=norm.cdf(x2,u,s)-norm.cdf(x1,u,s)
print(f"La probabilidad de que la estatura este entre 1.65 y 1.75 [m] es de: {Prob:.4f}")

# 4. Elección de distribuciones
# a) Poisson. Es ideal para eventos que ocurren en un intervalo de tiempo (cantidad de clientes por hora), bajo el 
# supuesto de que ocurren de manera aleatoria e independiente
# b) Exponencial. Se usa en el modelado de tiempos de espera (tiempo que tarda un archivo de bajarse de internet) y fallos de sistema
# c) Binomial. Es apta para un numero fijo de intentos (1000 articulos), y cada uno es independiente (pieza defectuosa).