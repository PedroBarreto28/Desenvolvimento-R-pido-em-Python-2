import os
import json
import sqlite3

def importar_estoque():

    pasta_base = os.path.dirname(os.path.abspath(__file__))

    # Arquivo JSON
    arquivo_json = os.path.join(pasta_base, 'dados_estoque.json')

    # Banco SQLite
    banco_dados = os.path.join(pasta_base, 'controle_estoque.db')

    # Conexão com banco
    conexao = sqlite3.connect(banco_dados)
    cursor = conexao.cursor()

    # Cria tabela
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS estoque (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            produto TEXT,
            quantidade INTEGER,
            valor REAL
        )
    ''')

    conexao.commit()

    # Verifica se arquivo existe
    if not os.path.exists(arquivo_json):
        print(f'Arquivo não encontrado: {arquivo_json}')
        conexao.close()
        return

    try:
        with open(arquivo_json, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)

        lista_dados = []

        for item in dados:

            produto = item.get('produto')
            quantidade = item.get('quantidade')
            valor = item.get('valor')

            lista_dados.append((produto, quantidade, valor))

        cursor.executemany(
            'INSERT INTO estoque (produto, quantidade, valor) VALUES (?, ?, ?)',
            lista_dados
        )

        conexao.commit()

        print('Dados importados com sucesso!')

    except json.JSONDecodeError:
        print('Erro: JSON inválido.')
        conexao.rollback()

    except Exception as erro:
        print(f'Erro inesperado: {erro}')
        conexao.rollback()

    conexao.close()

    print('Processo finalizado.')

# Executa função
importar_estoque()