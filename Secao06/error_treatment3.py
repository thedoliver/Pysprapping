from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from bs4 import BeautifulSoup

def getTitulo(url):
    try:
        html = urlopen(url)
    except HTTPError as erro:
        print(f"Ocorreu um erro HTTP {erro}")
        return None
    except URLError as erro:
        print(f"Ocorreu um error de URL {erro}")
        return None
    except:
        print(f"Ocorreu um erro na pagina")
        return None
    try:
        bsObj = BeautifulSoup(html.read(), "html.parser")
        titulo = bsObj.body.a
    except AttributeError as erro:
        print(f"Ocorreu em error ao acessar a tag h1: {erro}")
        return None
    except:
        print("Ocorreu um erro ao acessar o conteudo da pagina!")
        return None
    return titulo

titulo = getTitulo(input("Informa a URL completa: "))

if titulo is not None:
    print(titulo)
else:
    print("Nenhum titulo foi encontrado.")