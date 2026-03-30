import random
def jogar():
    # criar um menu de opções pro usúario
    print("1 - Nível 1")
    print("2 - Nível 2")
    print("3 - Nível 3")
    print("4 - Nível 4")

    opcao = int(input("Digite a opção desejada (1 a 4):"))
    if opcao == 1:
        print("Selecionou 1")
        sorteio_max = 10
        tentativa_max = 6
    elif opcao == 2:
        print("Selecionou 2")
        sorteio_max = 18
        tentativa_max = 3
    elif opcao == 3:
        print("Selecionou 3")
        sorteio_max = 24
        tentativa_max = 2
    elif opcao == 4:
        print("Selecionou 4")
        sorteio_max = 35
        tentativa_max = 1
    else:
        print("Opção inválida!, Dificuldaade 4 foi escolhido automaticamente")
        sorteio_max = 35
        tentativa_max = 1

    tentativa = 1
    errou = True

    numero = random.randint(0, sorteio_max)

    while(tentativa <= tentativa_max):
        print("Tentativa:", tentativa)
        chute = int(input(f"Digite o seu chute (0 a {sorteio_max}):"))
        if chute == numero:
            print("Parabéns, você acertou")
            errou = False
            break
        else:
            print("Errou :c")
            if numero > chute:
                print("O número sorteado é maior")
            else: 
                print("O número sorteado é menor")
        tentativa = tentativa + 1
        
    if errou == True:
        print("O número sorteado era:", numero) # mostra pra quem errou
    print("### FIM DO JOGO ###")

if (__name__ == "__main__"):
    jogar()