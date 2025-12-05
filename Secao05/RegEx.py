'''
variavel = re.funcao(padrao, string, flag)
'''
import re

texto = ("Esta é a aula de Python. Está aula é sobre Expressoes Regulares. "
         "Espero que goste desta aula")

padrao = "Abacate"

resultado = re.search(padrao, texto)
print(resultado)

# retorna a palavra em si
if resultado:
    print(resultado.group())
else:
    print("Não encontrado")


padrao = "[aáeé]"

if resultado:
    print(resultado.group())
else:
    print("Não encontrado")

resultado = re.findall(padrao, texto)
print(resultado)

'''
Exibi todas as minusculas
'''

padrao = "[a-z]"
resultado = re.findall(padrao, texto)
print(resultado)

'''
Exibi todas as maiuscula
'''

padrao = "[A-Z]"
resultado = re.findall(padrao, texto)
print(resultado)

padrao = "[0-9]"
resultado = re.findall(padrao, texto)
print(resultado)

