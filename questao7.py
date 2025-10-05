from utils import leia_int, leia_float

def percentual_divida(renda: float, dividas: float) -> float:
    """Calcula percentual de dívida em relação à renda. Se renda <=0 retorna 100."""
    if renda <= 0:
        return 100.0
    return (dividas / renda) * 100.0

def classifica_risco(renda: float, porcentg_divida: float) -> str:
    """Classifica risco financeiro com base em renda e percentual de dívidas."""
    if renda < 2000 and porcentg_divida > 50:
        return "alta"
    if (2000 <= renda <= 5000) or (30 <= porcentg_divida <= 50):
        return "média"
    if renda > 5000 and porcentg_divida < 30:
        return "baixa"
    return "entre média-baixa"

def executar() -> None:
    """Interativo: lê idade, renda, dívidas e mostra classificação de risco."""
    idade = leia_int("digite sua idade: ")
    renda = leia_float("digite sua renda mensal: ")
    dividas = leia_float("digite o total das suas dívidas: ")
    pct = percentual_divida(renda, dividas)
    print(f"percentual de dívida: {pct:.1f}%")
    print(f"classificação de risco: {classifica_risco(renda, pct)}")
