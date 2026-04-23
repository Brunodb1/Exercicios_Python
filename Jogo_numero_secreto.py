import random

numeroSecreto = random.randint(1, 100)
cont = 1

while True:
    nUsuario = int(input("Qual o número secreto?: "))
    if nUsuario == numeroSecreto:
        print(f"Você acertou, o número secreto é {numeroSecreto}!")
        print(f"Você precisou de {cont} tentativa(as).")
        break
    elif nUsuario > numeroSecreto:
        print(f"O número é menor que {nUsuario}!")
    else:
        print(f"O número é maior que {nUsuario}!")
    cont += 1