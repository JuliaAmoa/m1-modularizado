from typing import Tuple
from utils import leia_int

def anoB (ano):
    return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)

def data_valida(dia: int, mes: int, ano: int) -> bool:
    """Verifica se a data é válida considerando meses e ano bissexto."""
    if mes < 1 or mes > 12 or dia < 1:
        return False
    if mes in (1, 3, 5, 7, 8, 10, 12):
        return dia <= 31
    if mes in (4, 6, 9, 11):
        return dia <= 30
    if mes == 2:
        if anoB(ano):
            return dia <= 29
        else:
            return dia <= 28
    else:
        return False

def executar() -> None:
    """Interativo: lê dia, mês e ano e informa validade."""
    dia = leia_int("digite o dia: ")
    mes = leia_int("digite o mês: ")
    ano = leia_int("digite o ano: ")
    if data_valida(dia, mes, ano):
        print("data válida!")
    else:
        print("data inválida")
