coroa = bool(input("Você tem uma coroa? ")) #não escreva nada se for falso
capa = bool(input("Você tem uma capa? ")) #não escreva nada se for falso

if coroa and capa:
    print("Você é o Rei")
elif capa and not coroa:
    print("Você é um super-herói")
elif coroa and not capa:
    print("Você é um abacaxi")
else: print("você é um cidadão comum")