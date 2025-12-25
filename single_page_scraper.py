import requests
from bs4 import BeautifulSoup
from condition import Condition
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                         '(KHTML, like Gecko) Chrome/132.0.0.0  Safari/537.36'}
url = "https://medlineplus.gov/ency/article/001662.htm"

page = requests.get(url, headers=headers)
# scrape the contents of the page
soup = BeautifulSoup(page.content, 'html5lib')

# Get the name of the condition
condition_name = soup.find('h1').text.strip().lower()
sections = soup.find_all(class_='section')
# these are the sections we want to extract specifically
target_sections = ['causes', 'symptoms', 'exams and tests', 'treatment', 'outlook (prognosis)'
    ,'possible complications', 'when to contact a medical professional',
                     'prevention', 'alternative names']

causes = []
high_risk_causes = []
scraped_condition = []
symptoms =[]
exams_tests_par = []
possible_complications =[]
possible_complications_list = []
professional_help = []
prevention = []
prevention_list = []
alt_names = []
# these are the <p> elements we do nto want included
excluded_phrases = ['Symptoms may include any of the following:', 'These factors raise your risk for labyrinthitis:'
                    , 'Contact your provider if:', 'Call 911 or the local emergency number if you have any of the following severe symptoms:']

# variables for object creation

# get the relevant content for each section
for section in sections:
    section_name = section.find(class_='section-title')
    section_name_text = section_name.text.strip().lower()  if section_name else None
    if section_name_text in target_sections:
        # for version 3.10 use match statement
        paragraphs = []

        for p in section.find_all('p'):
            text = p.get_text(strip=True)
            if any(phrase in text for phrase in excluded_phrases):
                continue # skip the <p> element

            paragraphs.append(text)
        # causes_section = soup.find(attrs={'id':'section-1'})
        unordered_lists = section.find_all('ul')
        list_items = []
        if unordered_lists:
            list_items = [[li.get_text(strip=True) for li in ul.find_all('li')] for ul in unordered_lists]

        if(section_name_text =='causes'):
            causes = paragraphs
            high_risk_causes = list_items
        elif (section_name_text =='symptoms'):
            symptoms = list_items
        elif (section_name_text =='exams and tests'):
            if paragraphs:
                exams_tests_par = paragraphs
            if list_items:
                exams_tests_list = list_items
        elif (section_name_text =='treatment'):
            if paragraphs:
                treatment_par = paragraphs
            if list_items:
                treatment_list = list_items
        elif (section_name_text =='outlook (prognosis)'):
            if paragraphs:
                outlook_par = paragraphs
            if list_items:
                outlook_list = list_items
        elif (section_name_text =='possible complications'):
            if paragraphs:
                possible_complications = paragraphs
            if list_items:
                possible_complications_list = list_items
        elif (section_name_text =='when to contact a medical professional'):
            if list_items:
                professional_help = list_items
        elif (section_name_text =='prevention'):
            if paragraphs:
                prevention = paragraphs
            if list_items:
                prevention_list = list_items
        elif (section_name_text =='alternative names'):
            if paragraphs:
                alt_names = paragraphs

        # create an object
condition_data = Condition(condition_name,causes,high_risk_causes, symptoms,
                                   exams_tests_par, possible_complications, possible_complications_list, professional_help,
                                   prevention, prevention_list, alt_names)
print(condition_data)

        # create an object of the data scraped

