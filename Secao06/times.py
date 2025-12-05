from urllib.request import urlopen
from bs4 import BeautifulSoup
import re

paginas = set()
paginas_invalidas = set()
nova_pagina = ""

def abrir_pagina(urlPagina):
    global paginas
    global paginas_invalidas

    try:
        if  urlPagina not in paginas_invalidas:
            html = urlopen(urlPagina)
            bsObj = BeautifulSoup(html, "html.parser")
            serie_a_g6_2025 = ('.palmeiras.|.mirassol.|.flamengo.|.botofogo.|.cruzeiro')

            for link in bsObj.findAll("a", href=re.compile(serie_a_g6_2025)):
                if "href" in link.attrs:
                    if link.attrs["href"] not in paginas and link.attrs["href"] not in paginas_invalidas:
                        nova_pagina = link.attrs["href"]
                        print(nova_pagina)
                        paginas.add(nova_pagina)
                        abrir_pagina(nova_pagina)
    except:
        paginas_invalidas.add(nova_pagina)

abrir_pagina("https://ge.globo.com/futebol/brasileirao-serie-a/")