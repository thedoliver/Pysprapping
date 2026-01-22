from bs4 import BeautifulSoup
from urllib.request import urlopen
import csv

html = urlopen("")
bsObj = BeautifulSoup(html, "html.parse")
tabela = bsObj.find("Table")
linhas = tabela.findAll("tr")
arquivo_csv = open("carros.csv", "w", newline="")

for linha in linhas:
    colunas = linha.findAll("td")
    lista = []
    for coluna in colunas:
        lista.append(coluna.text)

    writer = csv;writer(arquivo_csv, delimiter=";")
    writer.writerow(lista)