# conversor-moedas-etl-python

Conversor de Cambial & Pipeline ETL (Python)

## Sobre o Projeto

Desenvolvimento de uma aplicação em Python para consulta e conversão de taxas de câmbio em tempo real. O objetivo da aplicação é permitir a conversão de valores monetários entre diferentes moedas, servindo também como um mini-pipeline ETL (Extract, Transform, Load).

O programa extrai os dados via API, processa o cálculo de conversão e guarda o histórico de todas as operações numa base de dados relacional (SQLite) e num ficheiro JSON.   

## Tecnologias Utilizadas

Linguagem: Python 3 
Bibliotecas Standard: sqlite3, json, datetime, os
Bibliotecas Externas: requests   
Fonte de Dados: Frankfurter API (API REST gratuita, sem necessidade de autenticação e com taxas atualizadas em tempo real).

## Funcionalidades Principais

Conversão em Tempo Real: Consulta imediata das taxas de câmbio atuais.   
Armazenamento Duplo (Load): Registo persistente das conversões de forma estruturada na base de dados relacional (historico.db) e em formato de texto (historico.json).   
Histórico e Auditoria: Menu interativo que permite consultar localmente todo o histórico de conversões anteriores armazenado na base de dados.   
Tratamento de Erros: Sistema robusto preparado para lidar com moedas inválidas, falhas de ligação (timeouts) ou inputs de valores não numéricos.   

## Como Executar o Projeto

Faça o download deste repositório para a sua máquina local: git clone https://github.com/marques243/conversor-moedas-etl-python.git
Certifique-se de que tem a biblioteca requests instalada: pip install requests
Execute o ficheiro principal no terminal:python conversorprojetofinal.py

## Desafios e Aprendizagens

Compreensão profunda de como consumir, extrair e manipular dicionários aninhados provenientes de uma resposta JSON de uma API REST.
Modelação e implementação de uma base de dados SQLite através de código Python puro, garantindo a gravação estruturada da informação.
Garantir que o tratamento de erros e exceções cobre todas as situações de falha sem interromper abruptamente a execução do programa.
