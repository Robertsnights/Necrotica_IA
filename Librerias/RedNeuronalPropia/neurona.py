import math
import random

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def FunAnd():
    datos = [([0, 0], 0), ([0, 1], 0), ([1, 0], 0), ([1, 1], 1)]
    w1 = random.uniform(-1, 1)
    w2 = random.uniform(-1, 1)
    b = random.uniform(-1, 1)
    tasa = 0.5

    for epoch in range(10000):
        for (x1, x2), salida_esperada in datos:
            z = w1 * x1 + w2 * x2 + b
            salida = sigmoid(z)
            error = salida_esperada - salida
            w1 += tasa * error * salida * (1 - salida) * x1
            w2 += tasa * error * salida * (1 - salida) * x2
            b += tasa * error * salida * (1 - salida)
        for (x1, x2), salida_esperada in datos:
            z = w1 * x1 + w2 * x2 + b
            salida = sigmoid(z)
            print(f"Entrada: ({x1}, {x2}), Salida esperada: {salida_esperada}, Salida obtenida: {salida:.4f}")

