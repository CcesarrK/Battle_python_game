
    #   Função focada em puxar as informações do .TXT
def LerJogador(file_path):
    try:
        Player = {}
        with open(file_path, 'r') as arq: # linha de codigo que interage diretamente com o .txt
                for linha in arq:
                        linha = linha.strip()
                        if '=' in linha:
                                chave, valor = linha.split("=")
                                valor = int(valor) if valor.isdigit() else valor
                                Player[chave] = valor
        Player["defendendo"] = False
        return Player
    except FileNotFoundError:
          print("O arquivo não foi encontrado")
