# Imports utilizados 
import time
import os
from ShowStats import mostrar_status
from DamageCalc import Calcular_dano

def turnos(atacante, defensor):
    # Introdução do turno atual
    os.system("cls || clear")
    print("=================================")
    print(f"        TURNO DE {atacante['NOME'].upper()}!!")
    print("=================================")
    mostrar_status(atacante, defensor)

    # Loop de batalha
    while True:
        try: # Area do Input 
            print("---------------------------------")
            action = int(input("Escolha a sua ação:\n\n1) Ataque Fisico \n2) Ataque Magico \n3) Defender \n>> "))
            if action in [1,2,3]:
                break
            else: # Tratativa de erro
                print("Use apenas números de 1 à 3!!!!")
        except ValueError:
            print("Escreva apenas números!!")

    if action == 3: # Status de defesa
        atacante["defendendo"] = True
        os.system("cls || clear")
        print(f"{atacante['NOME']} se DEFENDEU! Dano reduzido no proximo ataque")
        time.sleep(2)
        return
    
    dano = Calcular_dano(atacante, defensor, action)
    defensor['VIDA'] -= dano
    
    # Notificação de ação
    tipo_ataque = "FISICO" if action == 1 else "MÁGICO"
    os.system("cls || clear")
    print(f"\n{atacante['NOME']} usou ATAQUE {tipo_ataque}!!")
    time.sleep(1)
    print(f"{defensor['NOME'] } sofreu {dano} de dano!\n")
    time.sleep(2)
    if defensor['VIDA'] <= 0:
        defensor['VIDA'] = 0