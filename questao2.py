from typing import Tuple
from utils import leia_float

def tipo_triangulo(a: float, b: float, c: float) -> str:
    """Retorna o tipo do triângulo ou 'nao forma' se inválido."""
    if not (a + b > c and a + c > b and b + c > a):
        return "nao forma"
    if a == b == c:
        return "equilátero"
    if a == b or a == c or b == c:
        return "isósceles"
    return "escaleno"

def executar() -> None:
    """Interativo: lê 3 lados e imprime resultado."""
    lado1 = leia_float("Lado 1 em cm: ")
    lado2 = leia_float("Lado 2 em cm: ")
    lado3 = leia_float("Lado 3 em cm: ")
    tipo = tipo_triangulo(lado1, lado2, lado3)
    if tipo == "nao forma":
        print("Não forma um triângulo.")
    else:
        print(f"Forma um triângulo {tipo}.")
