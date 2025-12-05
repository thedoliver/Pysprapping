from urllib.request import urlopen
from bs4 import BeautifulSoup

html = urlopen("https://evaldowolkers.wordpress.com")
bsObj = BeautifulSoup(html, "html.parser")

print(bsObj.get_text())
print(bsObj.prettify())
print(bsObj.title.parent.name)
print(bsObj.title.string)
print(bsObj.title.string)
print(bsObj.head)
print(bsObj.body['class'])
print(bsObj.button)