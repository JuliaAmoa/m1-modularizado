from typing import List

def pontuacao_respostas(correta: List[str], resposta: List[str]) -> int:
    """Calcula pontuação conforme regras (10 por acerto, bônus por A, bônus CD, max 50)."""
    pontuacao = 0
    for i in range(len(correta)):
        if resposta[i] == correta[i]:
            pontuacao += 10
    if 'A' in resposta:
        pontuacao += 5
    for i in range(len(resposta) - 1):
        if resposta[i] == 'C' and resposta[i+1] == 'D':
            pontuacao += 5
            break
    return min(pontuacao, 50)

def executar() -> None:
    """Interativo: pergunta 4 cartas e imprime pontuação."""
    correta = ['B', 'C', 'D', 'A']
    resposta = []
    for i in range(4):
        carta = input(f"Digite a {i+1}ª carta (A, B, C ou D): ").upper()
        resposta.append(carta)
    print(f"Sua pontuação: {pontuacao_respostas(correta, resposta)}")
