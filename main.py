import requests

# get api_key from newsapi.org
api_key = "f70d6fd156df4bed9e854633f3be0b87"
url = "https://newsapi.org/v2/everything?q=tesla&" \
      "from=2025-10-26&sortBy=publishedAt&" \
      "apiKey=f70d6fd156df4bed9e854633f3be0b87"

r = requests.get(url)
content = r.json()
for article in content["articles"]:
    print (article["title"])
    print (article["description"])