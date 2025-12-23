from urllib.request import urlretrieve
from urllib.request import urlopen
from bs4 import BeautifulSoup

site = ""
html = urlopen(site + "")
bsObj = BeautifulSoup(html)
imageLocation = bsObj.find("a" ,{"title": ""}).find("img")["src"]
urlretrieve(site+imageLocation, "teste.jpg")
