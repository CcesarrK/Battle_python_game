#Main
#Todos os "imports" utilizados 
import random
import os
import time
from ler_jogador import *
from ShowStats import *
from DamageCalc import *
from ATKTurn import *
from vitoria import *

# Definindo a função main para começar o código
def main():
    #lendo os arquivos de cada jogador
    os.system("cls || clear")
    print("-----------------BEM-VINDOS LUTADORES-----------------\n")
    time.sleep(1)
    player1 = LerJogador('player1.txt')
    player2 = LerJogador('player2.txt')

    #mostrando atributos inicias de cada player
    print(">>>LUTADORES<<<")
    print(f"Jogador 1: {player1['NOME']} ({player1['VIDA']} HP)")
    time.sleep(1)
    print(f"Jogador 2: {player2['NOME']} ({player2['VIDA']} HP)")
    time.sleep(1)

    #escolhendo aleatoriamente 
    turno_atual = random.choice([1,2])

    # Loop de batalha baseados na vida de cada jogador
    while player1['VIDA'] > 0 and player2['VIDA'] > 0:
        if turno_atual == 1:
            turnos(player1,player2)
            turno_atual = 2
        else:
            turnos(player2,player1)
            turno_atual = 1

    # Bloco de If/Else, focado em demonstrar quem venceu e quem perdeu
    if player1['VIDA'] <= 0:
        os.system("cls || Clear")
        print(f"O {player1['NOME']} Foi DERROTADO!!")
        print("Mais sorte na proxima vez!")
        time.sleep(2)
        Vitoria(player2)
    else:
        os.system("cls || Clear")
        print(f"O {player2['NOME']} Foi DERROTADO!!")
        print("Mais sorte na proxima vez!")
        time.sleep(2)
        Vitoria(player1)

    # linha de codigo que transforma esse arquivo no principal
    #"Se (NOME) for igual à (MAIN), então execute a função main()"
if __name__ == "__main__":
    main()