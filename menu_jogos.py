import advinhacao
import forca

while True:
    print("1 - Adivinhação")
    print("2 - Forca")
    print("3 - Sair")

    opcao = int(input("Digite a opção desejada:"))

    if opcao == 1:
        advinhacao.jogar()
    elif opcao == 2:
        forca.jogar()
    
    elif opcao == 3:
        print("Saindo...")
        break
    else:
        print("Opção inválida!")
