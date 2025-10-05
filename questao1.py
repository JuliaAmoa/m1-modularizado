from typing import Tuple
from utils import leia_float, leia_int, percentual_para_str

def calcula_bonus(salario: float, tempo_anos: int) -> Tuple[float, float]:
    """Calcula bônus com base no salário e tempo (retorna (bonus, percentual))."""
    if salario < 2000:
        percentual = 0.20 if tempo_anos >= 5 else 0.10
    else:
        percentual = 0.05 if tempo_anos >= 5 else 0.0
    bonus = salario * percentual
    return bonus, percentual

def executar() -> None:
    """Função interativa para executar a questão 1."""
    salario = leia_float("Qual o salário do funcionário em reais?: R$ ")
    tempo = leia_int("Qual o tempo do funcionário dentro da empresa em anos?: ")
    bonus, percentual = calcula_bonus(salario, tempo)
    print(f'Bônus: R$ {bonus:.2f} ({percentual_para_str(percentual)})')
