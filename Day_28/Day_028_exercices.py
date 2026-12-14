import requests

response = requests.get('https://jsonplaceholder.typicode.com/posts/1', timeout=10)
print(response.status_code)
print(response.headers['Content-Type'])
print(response.json())

response = requests.post('https://jsonplaceholder.typicode.com/posts',
                         json={'title': 'Hello', 'body': 'World', 'userId': 1}, timeout=10)
print(response.status_code)
print(response.json())
