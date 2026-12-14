from collections import Counter

days = {
    13: 'List comprehension', 14: 'Higher order functions', 15: 'Type errors',
    16: 'Datetime', 17: 'Exception handling', 18: 'Regular expressions',
    19: 'File handling', 20: 'Package manager', 21: 'Classes and objects',
    22: 'Web scraping', 23: 'Virtual environment', 24: 'Statistics',
    25: 'Pandas', 26: 'Python web', 27: 'MongoDB', 28: 'API',
    29: 'Building API', 30: 'Conclusions',
}

for day, topic in days.items():
    print(f'Day {day}: {topic}')

words = Counter(word for topic in days.values() for word in topic.lower().split())
print(words.most_common(3))
