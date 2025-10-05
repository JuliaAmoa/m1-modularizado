from typing import Tuple

def leia_float(prompt: str) -> float:
    """Leia um float do usuário tratando ValueError e repetindo até entrada válida."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Digite um número válido.")

def leia_int(prompt: str) -> int:
    """Leia um int do usuário tratando ValueError e repetindo até entrada válida."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro válido.")

def percentual_para_str(p: float) -> str:
    """Retorna porcentagem formatada como 'X%' sem casas decimais."""
    return f"{p * 100:.0f}%"

def eh_bisexto(ano: int) -> bool:
    """Retorna True se o ano for bissexto."""
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
