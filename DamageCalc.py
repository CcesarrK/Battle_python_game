
    #   Função simples para calculo de dano
def Calcular_dano(atacante, defensor, tipo):
    if tipo == 1:
        dano = atacante["ATAQUE_FISICO"] - defensor["DEFESA"] / 2
    elif tipo == 2:
        dano = atacante["ATAQUE_MAGICO"] - defensor["DEFESA"] / 3
    else:
        dano = 0
    
    if defensor["defendendo"]:
        dano *= 0.6
        defensor["defendendo"] = False
    
    if dano < 0:
        dano = 0
    return int(dano)