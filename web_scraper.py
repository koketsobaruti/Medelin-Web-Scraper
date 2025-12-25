# get the list of links to the next alpahbet
from bs4 import BeautifulSoup
import requests

base_url = 'https://medlineplus.gov/encyclopedia.html'

page = requests.get(base_url)
soup = BeautifulSoup(page.content, 'html5lib')

unordered_list = soup.find(class_ = 'alpha-links')
for ul in unordered_list:
    a_tag = ul.find('a')
    a = a_tag['href']
    print(a)
