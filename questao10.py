from typing import Tuple

def valida_senha(senha: str) -> Tuple[bool, str]:
    """Valida senha segundo regras; retorna (válida, motivo se inválida)."""
    if len(senha) < 8:
        return False, "Senha muito curta"
    if not any(c.isupper() for c in senha):
        return False, "Precisa conter 1 letra maiúscula"
    if not any(c.islower() for c in senha):
        return False, "Precisa conter 1 letra minúscula"
    if not any(c.isdigit() for c in senha):
        return False, "Precisa conter 1 número"
    if not any(c in "!@#$%" for c in senha):
        return False, "Precisa conter 1 símbolo !@#$%"
    return True, "Senha válida!"

def executar() -> None:
    """Interativo: pede senha e informa se é válida."""
    senha = input("Crie uma senha (mínimo 8 caracteres, 1 letra maiúscula, 1 letra minúscula, 1 número, 1 símbolo !@#$%): ")
    ok, msg = valida_senha(senha)
    if ok:
        print(msg)
    else:
        print(f"Senha inválida: {msg}")
