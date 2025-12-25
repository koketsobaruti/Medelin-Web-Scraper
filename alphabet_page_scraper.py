import requests
from bs4 import BeautifulSoup
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                         '(KHTML, like Gecko) Chrome/132.0.0.0  Safari/537.36'}
base_url = "https://medlineplus.gov/ency/encyclopedia_A.htm"
url = "https://medlineplus.gov"
# we get the result of the request.get() method which returns a res object
# containing the server response to the HTTPs request
main_page = requests.get(base_url)
headers = headers

soup = BeautifulSoup(main_page.text, 'html.parser')
#  get the ul object from the the page
ul = soup.find('ul')
# get the urls that are listed in the <li> elements
links = ul.find('li')

# Loop through each link to get the attributes of each page's condition
for link in links:
    a_tag = link.find('a')
    if a_tag:
        second_url = a_tag['href']

#         create the full url to redirect to the page
        full_url = (url+second_url)

        # pass to the class for single_page_scraper which returns an object of a condition
        # condition_obj = single_scraper(full_url)
        # if condition_obj:
            ## append to the list of conditions scraped
            # conditions.append()

        condition = requests.get(full_url)
        condition_soup = BeautifulSoup(condition, 'html.parser')
        # check if it is a condition page
        h2_elements = condition_soup.find.find_all('h2')
        if any('symptoms' in h2.text.strip().lower() for h2 in h2_elements):
            condition_name = condition_soup.find()

