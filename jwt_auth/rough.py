import requests
import json

url = "https://jsonplaceholder.typicode.com/todos"
resp = requests.get(url)

data = resp.json()

print(type(data[0]))
print(data[0])