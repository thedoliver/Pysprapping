from urllib.error import HTTPError, URLError
from urllib.request import urlopen

from bs4 import BeautifulSoup

# html = urlopen("http://www.udemy.com")
# print(f"Html: {html.read()}")

try:
    html = urlopen("http://www.udemy.com")
    print(f"Html: {html.read()}")
except HTTPError as error:
    print(f"The request failed with error code: {error.code}")

try:
    html = urlopen("http://www.dsadegefd.org")
except URLError as error:
    print(f"Error URL {error}")