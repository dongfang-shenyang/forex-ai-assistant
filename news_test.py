import requests

URL = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(URL)
data = response.json()

print("Title:")
print(data["title"])