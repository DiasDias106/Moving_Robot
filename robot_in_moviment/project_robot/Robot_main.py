import time


def ler_mapa(nome_ficheiro):
 mapa = []
 with open(nome_ficheiro, "r", encoding="utf-8") as mapas:
     for linha in mapas:
         elemento = linha.strip().split()
         mapa.append(elemento)
 return mapa

def mostra_mapa(mapa):
    print("mapa original")
    for linha in mapa:
        print(linha)
    menu()

def mostra_mapa_codificado(mapa):
    print("mapa codificado")
    for linha in mapa:
        linha_codificada = []
        for l in linha:
           if l == ".":
               linha_codificada.append("~")
           else:
               linha_codificada.append("x")

        print(linha_codificada)
    menu()

def conta_obstaculos(mapa):
    print("Conta obstaculos")
    total = 0
    for i in range(10):
        for j in range(10):
            if mapa[i][j] == "#":
                print(f"linha: {i+1}, posicão: {j+1}")
                total += 1
    print(f"total de obstaculos: {total}")
    menu()

def movimenta_robo(mapa):
    print("Jogo do Robô")
    i = 0
    j = 0
    while i != 10 and j != 10:
        mapa[i][j] = "R"
        for linha in mapa:
            print(linha)
        print()
        print("W - andar para cima")
        print("S - andar para baixo")
        print("A - andar para esquerda")
        print("D - andar para Direita")
        tecla = input("Introduza um comando de movimento: ")

        if tecla == "w" and i > 0:
            i -= 1
            if mapa[i][j] == "#":
                print("Embateu num obstaculo, tente novamente")
                limpa_mapa()
        elif tecla == "s" and i < 9:
            i += 1
            if mapa[i][j] == "#":
                print("Embateu num obstaculo, tente novamente")
                limpa_mapa()
        elif tecla == "a" and j > 0:
            j -= 1
            if mapa[i][j] == "#":
                print("Embateu num obstaculo, tente novamente")
                limpa_mapa()
        elif tecla == "d" and j < 9:
            j += 1
            if mapa[i][j] == "#":
                print("Embateu num obstaculo, tente novamente")
                limpa_mapa()
        if mapa[9][9] == "R":
            print("parabens chegou ao destino")
            return menu()
        posicao_atual = mapa[i][j]

def movimenta_robo_automatico(mapa):
    i = 0
    j = 0
    posicao = 0

    while i != 10 and j != 10:
        mapa[i][j] = "R"
        for linha in mapa:
            print(linha)
        print()

        if posicao in [0, 1, 5, 6, 8, 9, 16, 17, 18]:
            i += 1
        elif posicao in [3, 4, 7, 10, 11, 12, 13, 14, 15]:
            j += 1
        elif posicao == 19:
            mapa[j][i] = "R"
            for linha in mapa:
                print(linha)
            print("Solução para o percurso Demonstrada")
            break

        time.sleep(3)
        posicao += 1
        mapa[i][j] = " "



def limpa_mapa():
    m = ler_mapa("mapa.txt")
    movimenta_robo(m)











def menu():
    print("Escolha a opção que pretende")
    print("1 - Ver mapa")
    print("2 - Ver mapa alterado")
    print("3 - ver quantidade de obstaculos")
    print("4 - jogo do robô")
    print("5 - jogo do robô(Automatico)")
    print("6 - Sair")
    m = ler_mapa("mapa.txt")
    escolha = int(input("escolha uma opção:"))
    if escolha == 1:
        mostra_mapa(m)
    elif escolha == 2:
        mostra_mapa_codificado(m)
    elif escolha == 3:
        conta_obstaculos(m)
    elif escolha == 4:
        movimenta_robo(m)
    elif escolha == 5:
        movimenta_robo_automatico(m)
    elif escolha == 6:
        print("programa encerrado")
        return 0
    else:
        print("opção não existente por favor introduza um numero valido")






menu()