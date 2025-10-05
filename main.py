from typing import Dict
import questao1
import questao2
import questao3
import questao4
import questao5
import questao6
import questao7
import questao8
import questao9
import questao10

def menu() -> None:
    """Mostra menu para o usuário escolher qual questão executar."""
    opcoes: Dict[str, str] = {
        "1": "Questão 1 - Bônus por salário/tempo",
        "2": "Questão 2 - Tipo de triângulo",
        "3": "Questão 3 - IMC",
        "4": "Questão 4 - Média e situação",
        "5": "Questão 5 - Validação de data",
        "6": "Questão 6 - Status de voto",
        "7": "Questão 7 - Classificação de risco financeiro",
        "8": "Questão 8 - Pontuação cartas",
        "9": "Questão 9 - Cliente VIP / desconto",
        "10": "Questão 10 - Validação de senha",
        "0": "Sair"
    }
    while True:
        print("\nEscolha uma opção:")
        for k, v in opcoes.items():
            print(f"{k}. {v}")
        escolha = input("Opção: ").strip()
        if escolha == "0":
            print("Saindo.")
            break
        if escolha == "1":
            questao1.executar()
        elif escolha == "2":
            questao2.executar()
        elif escolha == "3":
            questao3.executar()
        elif escolha == "4":
            questao4.executar()
        elif escolha == "5":
            questao5.executar()
        elif escolha == "6":
            questao6.executar()
        elif escolha == "7":
            questao7.executar()
        elif escolha == "8":
            questao8.executar()
        elif escolha == "9":
            questao9.executar()
        elif escolha == "10":
            questao10.executar()
        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    menu()
