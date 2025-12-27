'''

 pip install mysql-connector-python

'''


import mysql.connector


conexao = mysql.connector.connect(user='root', password='1234', host='127.0.0.1', database='agenda')


conexao.close()


#----------------------------------
from mysql.connector import connection
con = connection.MySQLConnection(user='root', password='1234', host='127.0.0.1', database='agenda')
con.close()

#----------------------------------

from mysql.connector import errorcode

try:
    conn = mysql.connector.connect(user='root', password='1234', host='127.0.0.1', database='agenda')
except mysql.connector.Error as erro:
    if erro.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        print("Usuarios ou senha inválidados")
    elif erro.errno == errorcode.ER_BAD_DB_ERROR:
        print("Banco de dados nao existe")
    else:
        print(erro)
else:
    conn.close()
#----------------------------------
'''
*args -> argument unpacking e utilizado para desempacotar argumentos de um dicionarios
**kwargs -> keyword argument unpacking e é ultilizado para "desempacotrar" baseado em palavra-chave
'''

def teste(nome, sobrenome):
    print(f'O nome é: {nome}')
    print(f'O sobrenome é: {sobrenome}')

dic = {'nome':'denis', 'sobrenome': 'machado'}
print(*dic)

dic = {'nomex':'denis', 'sobrenome': 'machado'}
teste(**dic)

#----------------------------------

configuracao = {
    'user': 'root',
    'password': '1234',
    'host': '127.0.0.1',
    'database': 'agenda'
}

conexao = mysql.connector.connect(**configuracao)
conexao.close()