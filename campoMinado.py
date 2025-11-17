import random
import time
import os
from colorama import Fore, Style

from rich.console import Console
console = Console()

PositionBombAndClean = "💣💣💣💣💣💣💣💣💣💣⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜⬜"
band = "🚩"

bandeira = 10

figuras = list(PositionBombAndClean)

print("."*40)
console.print("[magenta]     💣 Jogo do Campo Minado 💣")
print("."*40)

nomeJogador = console.input("[magenta]Informe o seu nome: ")
totalPontos = 0

jogo = []
escolhas = []
bandeiras = []

def instrucoesJogo():
    # print("")
    pass

def preencheMatriz():
    for i in range(9):
        jogo.append([])
        escolhas.append([])
        bandeiras.append([])
        for _ in range(9):
            num = random.randint(0, len(figuras)-1)
            jogo[i].append(figuras[num])
            escolhas[i].append("🟦")
            bandeiras[i].append("🚩")
            figuras.pop(num)

# print(list(jogo))
# print(list(escolhas))
# print(list(bandeiras))
# print(bandeiras)

def cabecalhoTabuleiro():
    console.print("[magenta]*"*36)
    console.print(f"            🚩[magenta] {bandeira:^10} ")
    console.print("[magenta]*"*36)
    print()

def mostraTabuleiro():
    os.system("cls")
    cabecalhoTabuleiro()
    print("   1   2   3   4   5   6   7   8   9")
    for i in range(9):
        print(f"{i+1}",end="")
        for j in range(9):
            print(f" {escolhas[i][j]} ",end="")
        print("\n")

def mostraGabarito():
    os.system("cls")
    cabecalhoTabuleiro()
    print("   1   2   3   4   5   6   7   8   9")
    for i in range(9):
        print(f"{i+1}",end="")
        for j in range(9):
            print(f" {jogo[i][j]} ",end="")
        print("\n")

# def posicaoBandeira(x, y):
#     for i in range(9):
#         for j in range(9):
#             if i == escolhas[x] and j == escolhas[y]:
#                 escolhas[i][j] = bandeiras[i][j]

# instrucoesJogo()
preencheMatriz()
mostraTabuleiro()

tempoInicial = time.time()

def limpaCasas():
    num = random.randint(0,8)
    for i in range(num):
        for j in range(num):
            if escolhas[i][j] == "🟦" and jogo[i][j] == "⬜":
                if escolhas[i][j] != jogo[i][j]:
                    escolhas[i][j] = jogo[i][j]            

def fazEscolhas():
    while True:
        mostraTabuleiro()
        # posicBand = console.input("[green4]🚩 >> N° de linha e coluna: ")
        # if len(posicBand) == 2: 
        #     x = int(posicBand[0])-1
        #     y = int(posicBand[1])-1
        #     posicaoBandeira(x,y)
        #     break
        posicao = console.input("[magenta]🟦 >> N° de linha e coluna: ")

        if len(posicao) != 2:
            console.print("[magenta]Informe uma dezena, por exemplo, 12, 24, 31, ...")
            time.sleep(2)
            continue
        x = int(posicao[0])-1
        y = int(posicao[1])-1

        try:
            if escolhas[x][y] == "🟦":
                escolhas[x][y] = jogo[x][y]
                break
            else:
                console.print("[magenta]Posição já escolhida... escolha outra")
                time.sleep(2)
        except IndexError:
            console.print("[magenta]Posição Inválida... repita")
            time.sleep(2)
    return x, y

def verificaTabuleiro():
    faltam = 0
    for i in range(9):
        for j in range(9):
            if escolhas[i][j] == "🟦":
                faltam += 1
    return faltam

while True:
    x, y = fazEscolhas()
    mostraTabuleiro()

    if escolhas[x][y] == "⬜":
        limpaCasas()
        totalPontos += 10
        contador = verificaTabuleiro()
        if contador == 0:
            console.print("[cornflower_blue]Parabéns... Você Venceu!!! 🏆")
            break
        else:
            console.print(f"[magenta]Faltam {contador} posições para marcar")
            time.sleep(1.5)
    else:
        mostraGabarito()
        console.print("[dark_orange3]💣 BOOMMMMM... Você perdeu! 😞")
        break

tempoFinal = time.time()
duracaoJogo = tempoFinal - tempoInicial

print()
print("*"*40)
console.print(f"[magenta]Jogador: {nomeJogador}")
console.print(f"[magenta]Total de Pontos: {totalPontos}")
console.print(f"[magenta]Duração do Jogo: {int(duracaoJogo)} segundos")
print("*"*40)

dados = []
if os.path.isfile("ranking.txt"):
  with open("ranking.txt", "r") as arq:
    dados = arq.readlines()

dados.append(f"{nomeJogador};{totalPontos};{int(duracaoJogo)}\n")

with open("ranking.txt", "w") as arq:
  for dado in dados:
    arq.write(dado)

nomes = []
pontos = []
tempos = []

for dado in dados:
  partes = dado.split(";")
  nomes.append(partes[0])
  pontos.append(int(partes[1]))
  tempos.append(int(partes[2])*-1)

juntas = sorted(zip(pontos, tempos, nomes), reverse=True)
pontos2, tempos2, nomes2 = zip(*juntas)

print()
console.print("[green2]="*43)
console.print("[magenta]---------< RANKING DOS JOGADORES >---------")
console.print("[green2]="*43)
console.print("[blue3]Nº Nome do Jogador.........: Pontos Tempo.:")

for num, (nome, ponto, tempo) in enumerate(zip(nomes2, pontos2, tempos2), start=1):
  if nome == nomeJogador and ponto == totalPontos:    
    print(Fore.RED + f"{num:2d} {nome:25s}   {ponto:2d}  {tempo*-1:3d} seg", end="")
    print(Style.RESET_ALL)
  else:
    print(f"{num:2d} {nome:25s}   {ponto:2d}  {tempo*-1:3d} seg")