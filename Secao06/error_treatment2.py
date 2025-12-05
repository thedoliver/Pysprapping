from urllib.request import urlopen
from bs4 import BeautifulSoup

html = urlopen("https://www.udemy.com")
bsObj = BeautifulSoup(html.read(), "html.parser")

# try:
#     resultado = bsObj.html.tag_nao_existente.tag_vai_dar_erro
#     print(resultado)
# except AttributeError as error:
#     print(f" Error:  {error}")
#
#------------------------------------------

if bsObj.html.tag_nao_existente.tag_vai_dar_erro is not None:
    print(bsObj.html.tag_nao_existente.outratag)
else:
    print("BsObj.html.tag_nao_existente é none")