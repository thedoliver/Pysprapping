import requests
from pprint import pprint


def getEndereco(endereco):
    r = requests.get("" + endereco + "&key=SUA_KEY")

    return r.json()

pprint(getEndereco("Rua+Um+Sao+Paulo+SP"))


