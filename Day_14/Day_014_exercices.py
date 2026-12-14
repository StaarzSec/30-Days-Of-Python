import json
import os
import sys
from collections import Counter
from functools import reduce

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
sys.path.append(DATA)
from countries import countries as all_countries

countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# Exercice Level 1 :

# 1 :
# map    -> applies a function to every item and returns the same number of items
# filter -> keeps only the items for which the function returns True
# reduce -> combines all the items into a single value

# 2 :
# higher order function -> takes a function as a parameter or returns a function
# closure               -> inner function that remembers the variables of its outer function
# decorator             -> function that takes a function and returns an extended version of it

# 3 :
def square(x):
    return x ** 2

def is_even(x):
    return x % 2 == 0

def add(x, y):
    return x + y

print(list(map(square, numbers)))
print(list(filter(is_even, numbers)))
print(reduce(add, numbers))

# 4 :
for country in countries:
    print(country)

# 5 :
for name in names:
    print(name)

# 6 :
for number in numbers:
    print(number)


# Exercice Level 2 :

# 1 :
print(list(map(str.upper, countries)))

# 2 :
print(list(map(lambda n: n ** 2, numbers)))

# 3 :
print(list(map(str.upper, names)))

# 4 :
print(list(filter(lambda c: 'land' in c, countries)))

# 5 :
print(list(filter(lambda c: len(c) == 6, countries)))

# 6 :
print(list(filter(lambda c: len(c) >= 6, countries)))

# 7 :
print(list(filter(lambda c: c.startswith('E'), countries)))

# 8 :
print(reduce(add, map(square, filter(is_even, numbers))))

# 9 :
def get_string_lists(items):
    return [item for item in items if isinstance(item, str)]

print(get_string_lists(['Python', 3, 'Java', 4.5, True, 'C']))

# 10 :
print(reduce(lambda a, b: a + b, numbers))

# 11 :
print(reduce(lambda a, b: a + ', ' + b, countries[:-1])
      + ', and ' + countries[-1] + ' are north European countries')

# 12 :
def categorize_countries(pattern):
    return [c for c in all_countries if pattern in c.lower()]

for pattern in ['land', 'ia', 'island', 'stan']:
    print(pattern, categorize_countries(pattern))

# 13 :
def count_countries_by_letter(countries_list):
    return dict(Counter(c[0] for c in countries_list))

print(count_countries_by_letter(all_countries))

# 14 :
def get_first_ten_countries():
    return all_countries[:10]

print(get_first_ten_countries())

# 15 :
def get_last_ten_countries():
    return all_countries[-10:]

print(get_last_ten_countries())


# Exercice Level 3 :

with open(os.path.join(DATA, 'countries_data.json'), encoding='utf-8') as f:
    countries_data = json.load(f)

# 1 :
by_name = sorted(countries_data, key=lambda c: c['name'])
by_capital = sorted(countries_data, key=lambda c: c['capital'])
by_population = sorted(countries_data, key=lambda c: c['population'], reverse=True)
print([c['name'] for c in by_name[:10]])
print([(c['name'], c['capital']) for c in by_capital[:10]])
print([(c['name'], c['population']) for c in by_population[:10]])

# 2 :
languages = Counter(lang for c in countries_data for lang in c['languages'])
print(languages.most_common(10))

# 3 :
print([(c['name'], c['population']) for c in by_population[:10]])
