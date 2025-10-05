from utils import leia_float

def calcula_preco_final(preco: float, vip: bool) -> tuple[float, int]:
    """Calcula preço final e desconto aplicado (retorna (preco_final, desconto_percent))."""
    desconto = 0
    if preco >= 100:
        desconto = 20
    elif preco >= 50:
        desconto = 10
    else:
        desconto = 0
    if vip:
        desconto += 5
    preco_final = preco * (1 - desconto / 100)
    return preco_final, desconto

def executar() -> None:
    """Interativo: lê preço e VIP e imprime desconto e preço final."""
    preco = leia_float("digite o preço do produto: ")
    vip_input = input("voce é cliente VIP? (sim/nao): ").strip().lower()
    vip = vip_input == "sim"
    preco_final, desconto = calcula_preco_final(preco, vip)
    print(f"\ndesconto adicionado: {desconto}%")
    print(f"preço final com desconto: R$ {preco_final:.2f}")
