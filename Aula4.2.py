numero_secreto = 5
palpite = 0
while palpite != numero_secreto:
    palpite = int(input("Digite o número secreto: "))
    if palpite != numero_secreto:
        print("Errado! Tente novamente.")
print("Parabéns! Você acertou o número!")
