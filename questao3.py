from utils import leia_float

def calcula_imc(peso: float, altura: float) -> float:
    """Retorna o IMC calculado."""
    return peso / (altura ** 2)

def classifica_imc(imc: float) -> str:
    """Retorna a classificação do IMC."""
    if imc < 18.5:
        return "Abaixo do peso"
    if imc < 25:
        return "Peso normal"
    if imc < 30:
        return "Sobrepeso"
    if imc < 35:
        return "Obesidade grau I"
    if imc < 40:
        return "Obesidade grau II"
    return "Obesidade grau III"

def executar() -> None:
    """Interativo: lê peso/altura e mostra IMC e classificação."""
    peso = leia_float("Digite seu peso (kg): ")
    altura = leia_float("Digite sua altura (m): ")
    imc = calcula_imc(peso, altura)
    print(f"seu IMC é: {imc:.2f}")
    print(f"Classificação: {classifica_imc(imc)}")
