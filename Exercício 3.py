import numpy as np

numeros = np.random.randint(1, 101, 10)
print(f"\nNúmeros: {numeros}\n")

minimo = numeros.min()
maximo = numeros.max()

normalizacao = (numeros - minimo) / (maximo - minimo)
print(f"Normalização: {normalizacao}")