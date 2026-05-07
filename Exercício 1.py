import numpy as np

temperaturas = np.random.randint(20, 81, 30)

print(f"Temperaturas: {temperaturas}")
print(f"A temperatura máxima é: {temperaturas.max()}")
print(f"A temperatura mínima é: {temperaturas.min()}")
print(f"A média mensal é: {temperaturas.mean()}")

limite = temperaturas[temperaturas > 75]

print(f"Temperaturas acima de 75: {limite}")
