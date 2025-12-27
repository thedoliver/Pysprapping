import csv

telefones = [['Nome', 'Telefone', 'Celular'],
            ['aaaaa', '11111111', '4444444444'],
            ['bbbbbb', '22222222', '5555555555'],
            ['cccccc', '33333333', '66666666666']]

with open("exemplo2.csv", "w", newline="") as arq:
    writer = csv.writer(arq)
    writer.writerows(telefones)