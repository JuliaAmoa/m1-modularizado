from utils import leia_int

def status_voto(idade: int, nacionalidade: str) -> str:
    """Retorna status do voto: 'Não pode votar', 'Voto opcional' ou 'Voto obrigatório'."""
    n = nacionalidade.strip().lower()
    if idade < 16:
        return "Não pode votar."
    if 16 <= idade < 18:
        return "Voto opcional."
    # 18 ou mais
    return "Voto obrigatório." if n == "brasileiro" else "Voto opcional."

def executar() -> None:
    """Interativo: lê idade e nacionalidade e imprime a regra de votação."""
    idade = leia_int("Digite sua idade: ")
    nacionalidade = input("Digite sua nacionalidade (brasileiro/estrangeiro): ")
    print(status_voto(idade, nacionalidade))
