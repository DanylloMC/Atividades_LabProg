def soma(a, b):
    if a < 1 or a > 1000 or b < 1 or b > 1000:
        raise ValueError("a e b devem estar entre 1 e 1000")
    resultado = a + b
    return resultado
