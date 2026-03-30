import random
def jogar():
    while True:
        print("1-Jogos")
        print("2-Personagens de series")
        print("3-Series animadas")
        print("4-Sair")
        opcao = int(input("Digite o tema desejada (Jogos a Series)"))

        if opcao == 1:
            print("Selecionado Jogos")
            arquivo = open("jogos.txt", "r")
        elif opcao == 2:
            print("Selecionado Personagens de series")
            arquivo = open("personagens.txt", "r")
        elif opcao == 3:
            print("Selecionado Series Animadas")
            arquivo = open("series.txt", "r")
        elif opcao == 4:
            break
        else: 
            print("Opção inválida!, Tema Jogos escolhido automaticamente")
            arquivo = open("jogos.txt", "r")


        palavras = []
        
        for linha in arquivo:
            palavras.append(linha.strip())


        palavra = random.choice(palavras)
        letras_acertadas = []
        for letra in palavra:
            if letra == "-":
                letras_acertadas.append("-")
            else:  
                letras_acertadas.append("_")


        acertou = False
        enforcou = False
        erros = 0 
        tentativa = 1
        limite_tentativa = len(palavra) + 6 
        def mostrarPalavra():
            for letra in letras_acertadas:
                print(letra, end =" ")
            print("")
        while(not acertou and not acertou):
            mostrarPalavra()
            chute = input("Digite uma letra:")
            if(palavra.count(chute.upper()) == 0):
                erros = erros + 1
            print(erros)

            indice = 0
            for letra in palavra:
                if (chute.upper() == letra):
                    letras_acertadas[indice] = letra 
                indice = indice + 1

            if (erros == 6):
                print("Você perdeu:(\nA palavra era:", palavra)
                enforcou = True

            if(letras_acertadas.count("_") == 0):
                print("Parabéns! Você descobriu a palavra!")
                mostrarPalavra()
                acertou = True 

            tentativa = tentativa + 1
if(__name__ == "__main__"):
    jogar()