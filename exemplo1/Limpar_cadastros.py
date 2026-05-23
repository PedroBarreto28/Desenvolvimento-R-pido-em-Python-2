import re
import csv
import os

def limpar_dados_clientes():

    padrao_email = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    padrao_telefone = r'\(?\d{2}\)?\s?\d{4,5}-?\d{4}'

    diretorio = os.path.dirname(os.path.abspath(__file__))

    arquivo_txt = os.path.join(diretorio, 'dados_clientes.txt')
    arquivo_csv = os.path.join(diretorio, 'resultado_clientes.csv')

    try:
        with open(arquivo_txt, 'r', encoding='utf-8') as arquivo_leitura, \
             open(arquivo_csv, 'w', encoding='utf-8', newline='') as arquivo_escrita:

            gravador = csv.writer(arquivo_escrita)

            # Cabeçalho
            gravador.writerow(['Nome Completo', 'Email', 'Contato'])

            for registro in arquivo_leitura:
                try:
                    registro = registro.strip()

                    # Ignora linhas vazias
                    if registro == "":
                        continue

                    # Busca informações
                    encontrar_email = re.search(padrao_email, registro)
                    encontrar_telefone = re.search(padrao_telefone, registro)

                    email = encontrar_email.group() if encontrar_email else 'EMAIL_INDISPONIVEL'
                    telefone = encontrar_telefone.group() if encontrar_telefone else 'TELEFONE_INDISPONIVEL'

                    # Remove email e telefone
                    nome_cliente = registro.replace(email if email != 'EMAIL_INDISPONIVEL' else '', '')
                    nome_cliente = nome_cliente.replace(telefone if telefone != 'TELEFONE_INDISPONIVEL' else '', '')

                    # Mantém apenas letras e espaços
                    nome_cliente = re.sub(r'[^a-zA-ZÀ-ÿ\s]', '', nome_cliente)

                    # Remove espaços repetidos
                    nome_cliente = " ".join(nome_cliente.split())

                    # Salva no CSV
                    gravador.writerow([nome_cliente, email, telefone])

                except Exception as erro_linha:
                    print(f'Falha ao processar: {registro}')
                    print(f'Erro identificado: {erro_linha}')

        print('Processamento finalizado com sucesso.')

    except FileNotFoundError:
        print('O arquivo dados_clientes.txt não foi localizado.')

# Chamada da função
limpar_dados_clientes()