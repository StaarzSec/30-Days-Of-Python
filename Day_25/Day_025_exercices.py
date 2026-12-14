import os

import pandas as pd

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')

# 1 :
df = pd.read_csv(os.path.join(DATA, 'hacker_news.csv'))

# 2 :
print(df.head())

# 3 :
print(df.tail())

# 4 :
titles = df['title']
print(titles)

# 5 :
print(df.shape)

# 5.1 :
print(df[titles.str.contains('python', case=False, na=False)])

# 5.2 :
print(df[titles.str.contains('javascript', case=False, na=False)])

# 5.3 :
df.info()
print(df.describe())
print(df.sort_values('num_points', ascending=False)[['title', 'num_points']].head(10))
print(df['author'].value_counts().head(10))
print(df['url'].str.extract(r'https?://(?:www\.)?([^/]+)')[0].value_counts().head(10))
