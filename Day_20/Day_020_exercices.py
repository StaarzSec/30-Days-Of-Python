import json
import os
import re
import statistics
from collections import Counter

import requests
from bs4 import BeautifulSoup

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def load_json(filename):
    with open(os.path.join(DATA, filename), encoding='utf-8') as f:
        return json.load(f)


# 1 :
romeo_and_juliet = 'https://www.gutenberg.org/cache/epub/1112/pg1112.txt'
text = requests.get(romeo_and_juliet, timeout=15).text
print(Counter(re.findall(r"[A-Za-z']+", text)).most_common(10))


# 2 :
cats_api = 'https://api.thecatapi.com/v1/breeds'
try:
    response = requests.get(cats_api, timeout=15)
    response.raise_for_status()
    cats = response.json()
except requests.RequestException:
    cats = load_json('cats.json')

def average_of_range(text):
    low, high = (float(n) for n in text.split('-'))
    return (low + high) / 2

def describe(values):
    return {
        'min': min(values),
        'max': max(values),
        'mean': round(statistics.mean(values), 2),
        'median': statistics.median(values),
        'std': round(statistics.stdev(values), 2),
    }

# 2.1 :
print(describe([average_of_range(cat['weight']['metric']) for cat in cats]))

# 2.2 :
print(describe([average_of_range(cat['life_span']) for cat in cats]))

# 2.3 :
breeds_by_country = {}
for cat in cats:
    breeds_by_country.setdefault(cat['origin'], []).append(cat['name'])
for country, breeds in sorted(breeds_by_country.items(), key=lambda item: -len(item[1])):
    print(country, len(breeds), breeds)


# 3 :
def language_name(lang):
    if isinstance(lang, str):
        return lang
    for key in ('name', 'english_name', 'english', 'en'):
        if key in lang:
            return lang[key]
    return str(lang)

def get_countries():
    api_key = os.environ.get('RESTCOUNTRIES_API_KEY')
    if not api_key:
        return [{'name': c['name'],
                 'area': c.get('area') or 0,
                 'languages': [language_name(l) for l in c.get('languages', [])]}
                for c in load_json('countries_data_long.json')]

    url = 'https://api.restcountries.com/countries/v5'
    headers = {'Authorization': f'Bearer {api_key}'}
    countries, offset = [], 0
    while True:
        params = {'response_fields': 'names.common,area.kilometers,languages',
                  'limit': 100, 'offset': offset}
        page = requests.get(url, headers=headers, params=params, timeout=15).json()['data']
        for c in page['objects']:
            countries.append({'name': c['names']['common'],
                              'area': (c.get('area') or {}).get('kilometers') or 0,
                              'languages': [language_name(l) for l in c.get('languages') or []]})
        if not page['meta']['more']:
            return countries
        offset += 100

countries = get_countries()

# 3.1 :
for c in sorted(countries, key=lambda c: c['area'], reverse=True)[:10]:
    print(c['name'], c['area'])

# 3.2 :
languages = Counter(lang for c in countries for lang in c['languages'])
print(languages.most_common(10))

# 3.3 :
print(len(languages))


# 4 :
soup = BeautifulSoup(requests.get('https://archive.ics.uci.edu/datasets', timeout=15).text, 'html.parser')
print(soup.title.get_text(strip=True))
print(sorted({a.get_text(strip=True) for a in soup.find_all('a', href=True)
              if a['href'].startswith('/dataset/') and a.get_text(strip=True)}))
