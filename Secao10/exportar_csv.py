import csv

arquivo = open("exemplo.csv", "w", newline="")

try:
    writer = csv.writer(arquivo, delimiter=';')
    writer.writerow(['Nome', 'Telefone', 'Celular'])
    writer.writerow(['aaaaa', '11111111', '4444444444'])
    writer.writerow(['bbbbbb', '22222222', '5555555555'])
    writer.writerow(['cccccc', '33333333', '66666666666'])



finally:
    arquivo.close()