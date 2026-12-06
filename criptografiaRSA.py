import random
import math

# ----- Menu -----
def menu():
    print("-------------------------- Criptografia RSA --------------------------")
    print("\nO que deseja fazer:")
    print("\n1 - Criptografar")
    print("2 - Decriptografar")
    print("3 - Sair")

    opcao = input("\nEscolha uma opção (1, 2 ou 3): ")

    if opcao == "1":
        criptografar_menu()
    elif opcao == "2":
        decriptografar_menu()
    elif opcao == "3":
        print("PROGRAMA ENCERRADO!")
    else:
        print("\nERRO. Escolha atentamente a opção!\n")
        menu()


# ----- Funções RSA -----
def numero_primo(num):
    if num < 2:
        return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True


def gerar_primo(bits):
    while True:
        num = random.getrandbits(bits)
        if numero_primo(num):
            return num


def gerador_de_chaves(bits):
    p = gerar_primo(bits)
    q = gerar_primo(bits)

    while p == q:
        q = gerar_primo(bits)

    n = p * q
    totiente = (p - 1) * (q - 1)

    e = random.randint(2, totiente - 1)
    while math.gcd(e, totiente) != 1:
        e = random.randint(2, totiente - 1)

    d = pow(e, -1, totiente)

    chave_publica = (e, n)
    chave_privada = (d, n)

    return chave_publica, chave_privada, p, q


def criptografar_texto(mensagem, chave_publica):
    e, n = chave_publica
    return [pow(ord(char), e, n) for char in mensagem]


def descriptografar_texto(mensagem_cripto, chave_privada):
    d, n = chave_privada
    return ''.join(chr(pow(char, d, n)) for char in mensagem_cripto)


# ----- Criptografar -----
def criptografar_menu():
    print("\n--------- Primeiro passo: gerar números primos e chaves ----------\n")
    print("# AVISO:")
    print("# Não gere números absurdamente grandes.")
    print("# Sugestão: entre 10 e 56 bits.\n")

    tamanho_bits = int(input("Digite o tamanho em bits: "))

    chave_publica, chave_privada, p, q = gerador_de_chaves(tamanho_bits)

    print(f"\nTamanho em bits: {tamanho_bits}")
    print(f"Números primos: p = {p}, q = {q}")
    print(f"Chave Pública (e, n): {chave_publica}")
    print(f"Chave Privada (d, n): {chave_privada}")

    with open("chave_publica.txt", "w", encoding="utf-8") as f:
        f.write(str(chave_publica))

    with open("chave_privada.txt", "w", encoding="utf-8") as f:
        f.write(str(chave_privada))

    print("\n---------------------------- Criptografar ----------------------------")
    print("\nATENÇÃO AO DIGITAR A CHAVE!")

    texto_chave_publica = input("\nDigite sua Chave Pública no formato (e, n): ")
    chave_publica = tuple(
        map(int, texto_chave_publica.replace("(", "").replace(")", "").split(","))
    )

    mensagem = input("\nDigite sua mensagem para criptografar: ")
    mensagem_cripto = criptografar_texto(mensagem, chave_publica)

    print(f"\nMensagem Criptografada: {mensagem_cripto}")

    with open("mensagem_criptografada.txt", "w", encoding="utf-8") as f:
        f.write(str(mensagem_cripto))

    voltar_menu()


# ----- Decriptografar -----
def decriptografar_menu():
    print("\n--------------------------- Decriptografar ---------------------------")
    print("\nATENÇÃO AO DIGITAR A CHAVE!")

    texto_chave_privada = input("\nDigite sua Chave Privada no formato (d, n): ")
    chave_privada = tuple(
        map(int, texto_chave_privada.replace("(", "").replace(")", "").split(","))
    )

    mensagem_cripto = list(
        map(
            int,
            input("\nDigite a mensagem criptografada no formato [...]: ")
            .replace("[", "")
            .replace("]", "")
            .split(","),
        )
    )

    mensagem_decripto = descriptografar_texto(mensagem_cripto, chave_privada)

    print(f"\nMensagem Decriptografada: {mensagem_decripto}")

    voltar_menu()


def voltar_menu():
    resposta = input("\nDeseja voltar ao menu? (sim ou nao): ").lower()
    if resposta == "sim" or resposta == "s":
        menu()
    else:
        print("PROGRAMA ENCERRADO!")


# ----- Início do programa -----
menu()
