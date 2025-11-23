import random 

print("=== JOGO DE ADIVINHAÇÃO ===")
print("Tente adivinhar o número entre 1 e 100!")

numero_secreto = random.randint(1, 100)
tentativas = 0 

while True:
    chute_str = input("Digite seu palpite: ")


    if not chute_str.isdigit():
        print("Por favor, digite apenas número inteiros.")
        continue 


    chute = int(chute_str)
    tentativas = tentativas + 1


    if chute < numero_secreto:
        print("Muito baixo! Tente um número maior.")
    elif chute > numero_secreto:
        print("Muito alto! Tente um número menor.")
    else:
        print("Parabéns! Você acertou!")
        print("Número de tentativas:", tentativas)
        break

print("Fim de jogo. Obrigado por jogar!")

