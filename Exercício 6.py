import numpy as np

imagem = np.random.randint(0, 256, (8, 8))

print("Imagem capturada:\n")
print(imagem)

regiao_central = imagem[2:6, 2:6]

print("\nRegião central 4x4:\n")
print(regiao_central)

media = np.mean(regiao_central)

print(f"\nMédia da intensidade: {media:.2f}")

if media > 120:
    print("Engrenagem centralizada e detectada")
else:
    print("Área vazia ou peça desalinhada")