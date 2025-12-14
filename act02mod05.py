# 1. Dintinguir entre un experimento aleatorio y deterministico
# a) Medir la altura de una persona:
# Es un experimento determinístico porque al medir la altura se obtiene un resultado concreto y predecible 
# (aunque pueda tener un pequeño margen de error, el resultado no depende del azar).
# b) Lanzar un dado de seis caras:
# Es un experimento aleatorio porque no se puede predecir con certeza qué número saldrá antes de lanzar el dado; 
# el resultado depende del azar.

# 2. Construcción de un Espacio Muestral
# Experimento: lanzar dos monedas al aire.
# Espacio muestral EM
EM={("Cara","Cara"),("Cara","Sello"),("Sello","Cara"),("Sello","Sello")}
print("Espacio Muestral:",EM)
# 3. Identificación de eventos aleatorios
# Considerando el experimento de lanzar un dado de 6 caras
# Evento de un numero par:
par = [2,4,6]
print("Evento: numero par =",par)
# Evento de obtener un numero menor que 3:
n_menor3=[1,2]
print("Evento.: numero menor que 3 =",n_menor3)
# 4. Calculo de probabilidades de un evento
# probabilidad de obtener un numero par al lanzar un dado de 6 caras
# casos favorables: 3 situaciones {2,4,6}
# casos posibles: 6 situaciones {1,2,3,4,5,6}
p_n_par=(3/6)*100
print("Probabilidad de numero par:",p_n_par,"%")
# 5. Arbol de probabilidades para lanzar una moneda  dos veces
#
#               Cara (1/4)
#            /
#        Cara
#       /    \
#      /        Sello (1/4)
#Moneda
#      \        Cara (1/4)
#       \     /
#        Sello
#             \
#               Sello (1/4)
#
#
