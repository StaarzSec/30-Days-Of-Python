import json
import os
import re
import sys
from collections import Counter

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
sys.path.append(DATA)
from stop_words import stop_words

SPEECHES = ['obama_speech.txt', 'michelle_obama_speech.txt',
            'donald_speech.txt', 'melina_trump_speech.txt']


def data_path(filename):
    return os.path.join(DATA, filename)


def get_text(source):
    for path in (source, data_path(source)):
        if os.path.isfile(path):
            with open(path, encoding='utf-8') as f:
                return f.read()
    return source


# Exercice Level 1 :

# 1 :
def count_lines_and_words(filename):
    lines = get_text(filename).splitlines()
    return len(lines), sum(len(line.split()) for line in lines)

for speech in SPEECHES:
    print(speech, count_lines_and_words(speech))

# 2 :
def most_spoken_languages(filename, n):
    with open(filename, encoding='utf-8') as f:
        countries = json.load(f)
    counts = Counter(lang for country in countries for lang in country['languages'])
    return [(count, lang) for lang, count in counts.most_common(n)]

print(most_spoken_languages(data_path('countries_data.json'), 10))
print(most_spoken_languages(data_path('countries_data.json'), 3))

# 3 :
def most_populated_countries(filename, n):
    with open(filename, encoding='utf-8') as f:
        countries = json.load(f)
    countries.sort(key=lambda c: c['population'], reverse=True)
    return [{'country': c['name'], 'population': c['population']} for c in countries[:n]]

print(most_populated_countries(data_path('countries_data.json'), 10))
print(most_populated_countries(data_path('countries_data.json'), 3))


# Exercice Level 2 :

# 1 :
def extract_incoming_emails(filename):
    return re.findall(r'^From (\S+@\S+)', get_text(filename), re.MULTILINE)

print(extract_incoming_emails('email_exchanges.txt'))

# 2 :
def find_most_common_words(source, n):
    words = re.findall(r"[A-Za-z']+", get_text(source))
    return [(count, word) for word, count in Counter(words).most_common(n)]

print(find_most_common_words('the cat and the dog and the bird', 3))

# 3 :
for speech in SPEECHES:
    print(speech, find_most_common_words(speech, 10))

# 4 :
def clean_text(text):
    return re.sub(r"[^a-z' ]", ' ', text.lower())

def remove_support_words(text):
    return [word for word in text.split() if word not in stop_words]

def check_text_similarity(source1, source2):
    words1 = set(remove_support_words(clean_text(get_text(source1))))
    words2 = set(remove_support_words(clean_text(get_text(source2))))
    return round(len(words1 & words2) / len(words1 | words2) * 100, 2)

print(check_text_similarity('michelle_obama_speech.txt', 'melina_trump_speech.txt'))

# 5 :
print(find_most_common_words('romeo_and_juliet.txt', 10))

# 6 :
lines = get_text('hacker_news.csv').splitlines()
print(sum(1 for line in lines if re.search(r'[pP]ython', line)))
print(sum(1 for line in lines if re.search(r'[jJ]ava[sS]cript', line)))
print(sum(1 for line in lines if 'Java' in line and 'JavaScript' not in line))
