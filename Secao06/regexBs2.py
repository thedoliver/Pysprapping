from urllib.request import urlopen, Request
from bs4 import BeautifulSoup
import re

#Error 403 porque alguns sites tratam scrapping
# html = urlopen("https://www.tudogostoso.com.br")

req = Request("https://www.tudogostoso.com.br", headers={'User-Agent': 'Mozilla/5.0'})
html = urlopen(req).read()
links = re.findall("a", {"href": re.compile("/categorias/[0-9]{4}-alimentacao.*")})

for link in links:
    print(link["href"])