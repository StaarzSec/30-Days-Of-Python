import re
from collections import Counter


# Exercice Level 1 :

# 1 :
paragraph = ('I love teaching. If you do not love teaching what else can you love. '
             'I love Python if you do not love something which can give you all the '
             'capabilities to develop an application what else can you love.')

def most_frequent_words(text):
    counts = Counter(re.findall(r'\w+', text))
    return sorted(((count, word) for word, count in counts.items()), reverse=True)

print(most_frequent_words(paragraph))

# 2 :
text = ('The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 '
        'in the negative direction, 0 at origin, 4 and 8 in the positive direction.')
points = sorted(int(p) for p in re.findall(r'-?\d+', text))
print(points)
print(points[-1] - points[0])


# Exercice Level 2 :

# 1 :
def is_valid_variable(name):
    return re.fullmatch(r'[A-Za-z_]\w*', name) is not None

print(is_valid_variable('first_name'))
print(is_valid_variable('first-name'))
print(is_valid_variable('1first_name'))
print(is_valid_variable('firstname'))


# Exercice Level 3 :

# 1 :
sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

def clean_text(text):
    return re.sub(r'[^A-Za-z ]', '', text)

def most_frequent_words_top(text, n=3):
    return [(count, word) for word, count in Counter(text.split()).most_common(n)]

cleaned_text = clean_text(sentence)
print(cleaned_text)
print(most_frequent_words_top(cleaned_text))
