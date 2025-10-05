from typing import Tuple
from utils import eh_bisexto, leia_int

def data_valida(dia: int, mes: int, ano: int) -> bool:
    """Verifica se a data é válida considerando meses e ano bissexto."""
    if mes < 1 or mes > 12 or dia < 1:
        return False
    if mes in (1, 3, 5, 7, 8, 10, 12):
        return dia <= 31
    if mes in (4, 6, 9, 11):
        return dia <= 30
    if mes == 2:
        return dia <= (29 if eh_bisexto(ano) else 28)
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
