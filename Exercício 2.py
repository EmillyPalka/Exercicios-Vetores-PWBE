import numpy as np

matriz = np.random.randint(-10, 10, (3, 3))
print(f"\nValores da matriz:\n {matriz}")

somaPrincipal = matriz.trace()
print(f"Soma dos valores da diagonal principal são: {somaPrincipal}")

somaSecundaria = np.fliplr(matriz).trace()
print(f"Soma dos valores da diagonal secundária são: {somaPrincipal}\n")

negativos = []

for linha in matriz:
    for valor in linha:
        if valor < 0:
            negativos.append(valor)

print(f"Matriz negativos: {negativos}")