op1 = "1. Graham Bell"
op2 = "2. Henry Ford"
op3 = "3. Thomas Edison"
op4 = "4. Henry Ford"
respostaCorreta = "3"

while True:
    rUsuario = input(f"Quem inventou a lâmpada?\n{op1}\n{op2}\n{op3}\n{op4}\nDigite o "
                     f"número que representa a opção correta: ")
    if rUsuario == respostaCorreta:
        print(f'Você acertou! A resposta é "{op3}"!!!')
        break
    else:
        print(f'A opção "{rUsuario}" está errada! Tente novamente!')
