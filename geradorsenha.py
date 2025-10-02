import secrets
import string

def gerar_senha(tamanho=12, usar_especiais=True):
    maiusculas = string.ascii_uppercase
    minusculas = string.ascii_lowercase
    numeros = string.digits
    especiais = "!@#$%&*"

    todos_caracteres = maiusculas + minusculas + numeros
    if usar_especiais:
        todos_caracteres += especiais

    senha = [
        secrets.choice(maiusculas),
        secrets.choice(minusculas),
        secrets.choice(numeros),
    ]

    if usar_especiais:
        senha.append(secrets.choice(especiais))

    senha.extend(secrets.choice(todos_caracteres) for _ in range(tamanho - len(senha)))
    secrets.SystemRandom().shuffle(senha)
    return ''.join(senha)

print("Senha segura:", gerar_senha(16))
