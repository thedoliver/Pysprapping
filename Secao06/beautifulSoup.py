from urllib.request import urlopen
from bs4 import BeautifulSoup

html = urlopen('http://localhost:8000/teste2.html')
bsObj = BeautifulSoup(html.read(), 'html.parser')
# print(bsObj.h1)
# print(bsObj.title)
print(bsObj.findAll('h1'))
print(bsObj.findAll('a'))

for link in bsObj.findAll('a'):
    print(link.get('href'))