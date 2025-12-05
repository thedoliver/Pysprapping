from bs4 import BeautifulSoup
from urllib.request import urlopen
import re

html = urlopen('http://www.pythonscraping.com/pages/page3.html')
soup = BeautifulSoup(html, 'html.parser')

images = soup("img", {"src":re.compile("\.{2}/img/gifts/img\d*\.jpg")})

for image in images:
    print(image["src"])
