import requests, json
import sqlite3
import os
from datetime import datetime


PASTA_ATUAL = os.path.dirname(os.path.abspath(__file__))
CAMINHO_DB = os.path.join(PASTA_ATUAL, "historico.db")

def obter_taxa(origem, destino):
    url = f"https://api.frankfurter.app/latest?from={origem}&to={destino}"
    try:
        resposta = requests.get(url)
        dados = resposta.json()
        return dados['rates'][destino]
    except: 
        return None
def iniciar_DB():
    conexao = sqlite3.connect(CAMINHO_DB)
    conexao = sqlite3.connect("historico.db")
    cursor = conexao.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT,
            moeda_origem TEXT,
            moeda_destino TEXT,
            valor REAL,
            taxa REAL,
            resultado REAL
        )
    ''')
    conexao.commit()
    conexao.close()

def guardar_historicoDB(registo):
    conexao = sqlite3.connect(CAMINHO_DB)
    conexao = sqlite3.connect("historico.db")
    cursor = conexao.cursor()
    
    
    cursor.execute('''
        INSERT INTO conversoes (data, moeda_origem, moeda_destino, valor, taxa, resultado)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (registo['data'], registo['de'], registo['para'], registo['valor'], registo['taxa'], registo['resultado']))
    
    conexao.commit()
    conexao.close()

def guardar_historico(registo):
    historico = []
    try:
        with open("historico.json", "r", encoding="utf-8") as f:
            historico = json.load(f)
    except FileNotFoundError:
        historico = []

    historico.append(registo)
    
    with open("historico.json", "w", encoding="utf-8") as f:
        json.dump(historico, f, indent=4)

def exibir_historico():
    try:
        with open("historico.json", "r", encoding="utf-8") as f:
            historico = json.load(f)
            for entrada in historico:
                print(f"[{entrada['data']}] {entrada['valor']} {entrada['de']} -> {entrada['resultado']:.2f} {entrada['para']}")
    except FileNotFoundError:
        print("Sem histórico de conversões.")

def exibir_historicoDB():
    conexao = sqlite3.connect("historico.db")
    cursor = conexao.cursor()
    
    
    cursor.execute("SELECT data, moeda_origem, moeda_destino, valor, taxa, resultado FROM conversoes")
    linhas = cursor.fetchall() 
    
    if not linhas:
        print("Sem histórico de conversões.")
    else:
        for linha in linhas:
            print(f"[{linha[0]}] {linha[3]} {linha[1]} -> {linha[5]:.2f} {linha[2]}")
            
    conexao.close()
def main():
    iniciar_DB()
    while True:
        print("\n--- CONVERSOR DE MOEDAS ---")
        print("1 - Converter")
        print("2 - Ver Histórico - JSON")
        print("3 - Ver Histórico - SQL")
        print("0 - Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            try:
                moeda_origem = input("Moeda de origem (ex: EUR): ").upper()
                moeda_destino = input("Moeda de destino (ex: USD): ").upper()
                valor = float(input("Valor a converter: "))
                
                taxa_atual = obter_taxa(moeda_origem, moeda_destino)
                
                if taxa_atual:
                    resultado = valor * taxa_atual
                    registo = {
                        "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
                        "de": moeda_origem,
                        "para": moeda_destino,
                        "valor": valor,
                        "taxa": taxa_atual,
                        "resultado": resultado
                    }
                    guardar_historico(registo)
                    guardar_historicoDB(registo)
                    print(f"\nResultado: {valor:.2f} {moeda_origem} = {resultado:.2f} {moeda_destino} ")
                else:
                    print("Erro: Moeda inválida ou falha de ligação.")
            except ValueError:
                print("Erro: Por favor, introduza um valor numérico válido.")

        elif opcao == "2":
            exibir_historico()
        elif opcao == "3":
            exibir_historicoDB()
        elif opcao == "0":
            print("A encerrar o programa...")
            break
        else:
            print("Opção inválida!")
main()