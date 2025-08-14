import random
import matplotlib.pyplot as plt

def simular_probabilidades(casillas=25, minas=3, simulaciones=100000):
    contador_minas = [0] * casillas

    for _ in range(simulaciones):
        minas_en_tablero = random.sample(range(casillas), minas)
        for mina in minas_en_tablero:
            contador_minas[mina] += 1

    probabilidades = [m / simulaciones for m in contador_minas]
    return probabilidades

# Ejecutar
probabilidades = simular_probabilidades()

# Visualizar
plt.bar(range(25), probabilidades, color='red')
plt.title("Probabilidad estimada de que cada casilla contenga una mina")
plt.xlabel("Casilla (0-24)")
plt.ylabel("Probabilidad")
plt.grid(True)
plt.show()
