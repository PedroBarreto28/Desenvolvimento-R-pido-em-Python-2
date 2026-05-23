import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os
import re
from datetime import datetime

diretorio_base = os.path.dirname(os.path.abspath(__file__))

# =========================
# CONEXÃO COM BANCO
# =========================

def abrir_banco():
    caminho = os.path.join(diretorio_base, 'empresa.db')
    return sqlite3.connect(caminho)

# =========================
# CRIAR TABELA
# =========================

def criar_tabela():
    try:
        conexao = abrir_banco()
        cursor = conexao.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS colaboradores (
                codigo INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                setor TEXT
            )
        ''')

        conexao.commit()
        conexao.close()

    except Exception as erro:
        registrar_erro(str(erro))

# =========================
# LOG DE ERROS
# =========================

def registrar_erro(mensagem):

    pasta_logs = os.path.join(diretorio_base, 'registros_logs')

    if not os.path.exists(pasta_logs):
        os.makedirs(pasta_logs)

    arquivo_log = os.path.join(pasta_logs, 'erros.txt')

    with open(arquivo_log, 'a', encoding='utf-8') as log:

        horario = datetime.now().strftime('%d/%m/%Y %H:%M:%S')

        log.write(f'[{horario}] {mensagem}\n')

# =========================
# IMPORTAÇÃO TXT
# =========================

def importar_arquivo():

    arquivo_txt = os.path.join(diretorio_base, 'funcionarios.txt')

    try:

        if not os.path.exists(arquivo_txt):
            raise FileNotFoundError('Arquivo TXT não encontrado.')

        with open(arquivo_txt, 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines()

        conexao = abrir_banco()
        cursor = conexao.cursor()

        for linha in linhas:

            dados = linha.strip().split(',')

            if len(dados) == 2:

                nome = dados[0]
                setor = dados[1]

                cursor.execute(
                    'INSERT INTO colaboradores (nome, setor) VALUES (?, ?)',
                    (nome, setor)
                )

        conexao.commit()
        conexao.close()

        messagebox.showinfo('Sucesso', 'Dados cadastrados com sucesso!')

        carregar_tabela()

    except Exception as erro:

        registrar_erro(f'Erro na importação: {erro}')

        messagebox.showerror(
            'Erro',
            'Não foi possível importar os dados.'
        )

# =========================
# CARREGAR TABELA
# =========================

def carregar_tabela(filtro=''):

    try:

        for item in tabela.get_children():
            tabela.delete(item)

        conexao = abrir_banco()
        cursor = conexao.cursor()

        cursor.execute('SELECT * FROM colaboradores')

        registros = cursor.fetchall()

        conexao.close()

        for registro in registros:

            texto = f'{registro[0]} {registro[1]} {registro[2]}'

            if filtro:

                try:
                    if re.search(filtro, texto, re.IGNORECASE):
                        tabela.insert('', tk.END, values=registro)

                except re.error:
                    pass

            else:
                tabela.insert('', tk.END, values=registro)

    except Exception as erro:
        registrar_erro(f'Erro ao carregar tabela: {erro}')

# =========================
# BUSCA
# =========================

def buscar_dados():

    pesquisa = campo_busca.get()

    carregar_tabela(pesquisa)

# =========================
# INTERFACE
# =========================

criar_tabela()

janela = tk.Tk()

janela.title('Sistema de Funcionários')

janela.geometry('650x450')

# TOPO
frame_topo = tk.Frame(janela, pady=10)
frame_topo.pack()

botao_importar = tk.Button(
    frame_topo,
    text='Importar Funcionários',
    command=importar_arquivo
)

botao_importar.pack()

# BUSCA
frame_busca = tk.Frame(janela, pady=5)
frame_busca.pack()

label_busca = tk.Label(
    frame_busca,
    text='Pesquisar:'
)

label_busca.pack(side=tk.LEFT)

campo_busca = tk.Entry(frame_busca, width=30)

campo_busca.pack(side=tk.LEFT, padx=5)

botao_busca = tk.Button(
    frame_busca,
    text='Buscar',
    command=buscar_dados
)

botao_busca.pack(side=tk.LEFT)

# TABELA
frame_tabela = tk.Frame(janela, padx=10, pady=10)

frame_tabela.pack(fill=tk.BOTH, expand=True)

colunas = ('Código', 'Nome', 'Setor')

tabela = ttk.Treeview(
    frame_tabela,
    columns=colunas,
    show='headings'
)

for coluna in colunas:
    tabela.heading(coluna, text=coluna)

tabela.pack(fill=tk.BOTH, expand=True)

carregar_tabela()

janela.mainloop()