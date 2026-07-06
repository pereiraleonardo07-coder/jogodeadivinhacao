import random

print("********************************")
print("Bem-vindo ao jogo de adivinhação")
print("********************************")

numero_secreto = random.randrange(1, 51)
total_tentativas = 10

while total_tentativas > 0:
    tentativa_atual = 11 - total_tentativas
    print("Tentativa {} de {}".format(tentativa_atual, 10))

    chute = input("Digite um número entre 1 e 50: ")
    print("Você digitou:", chute)

    try:
        chute_numerico = int(chute)
    except ValueError:
        print("Por favor, digite um número inteiro.")
        continue

    if chute_numerico < 1 or chute_numerico > 50:
        print("Você deve digitar um número entre 1 e 50.")
        continue

    if chute_numerico == numero_secreto:
        print("Parabéns! Você acertou!")
        break
    elif chute_numerico > numero_secreto:
        print("Você errou. O número secreto é menor.")
    else:
        print("Você errou. O número secreto é maior.")

    total_tentativas -= 1
    if total_tentativas > 0:
        print("Restam {} tentativas.".format(total_tentativas))
    else:
        print("Suas chances acabaram. O número secreto era {}.".format(numero_secreto))

print("Fim do jogo")