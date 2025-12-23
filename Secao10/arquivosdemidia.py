from urllib.request import urlretrieve
from urllib.request import urlopen
from bs4 import BeautifulSoup

downloadDirectory = "downloaded"
baseUrl = ""

def getAbsoluteURL(beseURL, source):
    if source.startswith("http://www."):
        url = "http://"+source[10:]
    elif source.startswith("http://"):
        url = source
    elif source.startswith("www."):
        url = "http://"+source
    else:
        url = baseUrl+"/"+source
    if baseUrl not in url or ".js" in url:
        return None
    return url

