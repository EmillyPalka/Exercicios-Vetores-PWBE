import numpy as np

drone_A = np.array([2.0, 4.5, 1.0])
drone_B = np.array([3.0, 5.0, 2.0])

distancia = np.linalg.norm(drone_A - drone_B)

print(f"Distância entre os drones: {distancia:.2f} metros")

if distancia < 2.5:
    print("ALERTA DE COLISÃO")