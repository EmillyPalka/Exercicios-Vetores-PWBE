import numpy as np

matriz = np.random.randint(50, 201, (4, 3))
print(matriz)

totalMaquina = matriz.sum(axis=1)
print(f"O total de produzido por cada máquina foi: {totalMaquina}")

totalTurno = np.sum(matriz, axis=0)
print(f"O total produzido por cada turno foi: {totalTurno}")

indice_maior = np.argmax(totalMaquina)
print(f"A máquina que teve maior produção foi a de índice: {indice_maior}")

