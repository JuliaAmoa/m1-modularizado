from utils import leia_float

def media_notas(n1: float, n2: float, n3: float) -> float:
    """Retorna a média; se alguma nota for zero, lança ValueError para reprovação automática."""
    if n1 == 0 or n2 == 0 or n3 == 0:
        raise ValueError("Reprovado automaticamente (nota zero em uma prova).")
    return (n1 + n2 + n3) / 3

def situacao_media(media: float) -> str:
    """Retorna situação com base na média."""
    if media >= 7:
        return "Aprovado"
    if media >= 5:
        return "Recuperação"
    return "Reprovado"

def executar() -> None:
    """Interativo: lê 3 notas e imprime média e situação."""
    n1 = leia_float("Digite a nota da 1ª prova: ")
    n2 = leia_float("Digite a nota da 2ª prova: ")
    n3 = leia_float("Digite a nota da 3ª prova: ")
    try:
        media = media_notas(n1, n2, n3)
        print(f"Média: {media:.2f}")
        print(f"Situação: {situacao_media(media)}")
    except ValueError as e:
        print(e)
