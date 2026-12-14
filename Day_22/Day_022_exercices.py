import json
import os
import re

import requests
from bs4 import BeautifulSoup

HERE = os.path.dirname(os.path.abspath(__file__))
HEADERS = {'User-Agent': '30DaysOfPython-exercises/1.0'}


def get_soup(url):
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()
    return BeautifulSoup(response.text, 'html.parser')


def save_json(data, filename):
    with open(os.path.join(HERE, filename), 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def clean(text):
    text = re.sub(r'\[[^\]]*\]', '', text)
    text = re.sub(r'(\w)- (\w)', r'\1-\2', text)
    return re.sub(r'\s+', ' ', text).strip()


# 1 :
def scrape_bu_facts():
    soup = get_soup('https://www.bu.edu/president/boston-university-facts-stats/')
    content = soup.find('article', class_='content-area')
    facts = {}
    group = None
    for element in content.find_all(['h4', 'article', 'li']):
        classes = element.get('class') or []
        if element.name == 'h4' and 'stat-group-title' in classes:
            group = facts.setdefault(element.get_text(strip=True), {})
        elif group is None:
            continue
        elif element.name == 'article' and 'bu-stat-single' in classes:
            title = element.find(class_='bu-stat-title').get_text(strip=True)
            value = element.find(class_='bu-stat-value-container').get_text('', strip=True)
            group[title] = value
        elif element.name == 'li':
            match = re.match(r'(.*?)\s+([\d$].*)$', element.get_text(' ', strip=True))
            if match:
                group[match.group(1)] = match.group(2)
    return facts

save_json(scrape_bu_facts(), 'bu_facts.json')


# 2 :
def scrape_uci_datasets():
    base = 'https://archive.ics.uci.edu'
    soup = get_soup(base + '/datasets')
    datasets = {}
    for a in soup.find_all('a', href=True):
        name = a.get_text(strip=True)
        if a['href'].startswith('/dataset/') and name:
            datasets[name] = base + a['href']
    return [{'name': name, 'url': url} for name, url in datasets.items()]

save_json(scrape_uci_datasets(), 'uci_datasets.json')


# 3 :
def scrape_presidents():
    soup = get_soup('https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States')
    table = soup.find('table', class_='wikitable')
    presidents = []
    for row in table.find_all('tr'):
        cells = [clean(cell.get_text(' ', strip=True)) for cell in row.find_all(['th', 'td'])]
        if not cells or not cells[0].isdigit() or len(cells) < 8:
            continue
        match = re.match(r'(.*?)\s*\((.*)\)', cells[2])
        name, life = match.groups() if match else (cells[2], '')
        presidents.append({
            'number': int(cells[0]),
            'name': name,
            'life': life.strip(),
            'term': cells[3],
            'party': cells[5],
            'election': cells[6],
            'vice_president': cells[7],
        })
    return presidents

save_json(scrape_presidents(), 'presidents.json')
