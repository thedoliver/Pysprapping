import csv

with open('') as arquivo:
    reader = csv.reader(arquivo, delimiter=';')
    for linha in reader:
        print(linha)