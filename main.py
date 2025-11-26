import requests
import send_email

# get api_key from newsapi.org
api_key = "f70d6fd156df4bed9e854633f3be0b87"
url = "https://newsapi.org/v2/everything?q=tesla&" \
      "from=2025-10-26&sortBy=publishedAt&" \
      "apiKey=f70d6fd156df4bed9e854633f3be0b87"

r = requests.get(url)
content = r.json()
msg = ""
msg_ext = ""
for index, article in enumerate(content["articles"]):
    if article["title"] is not None:
        msg = msg + article["title"] + article["description"] + 2*"\n"
    if index == 0:
        msg_ext = msg_ext + article["title"] + article["description"]
# UnicodeEncodeError: 'ascii' codec can't encode character '\u2026' in position 345: ordinal not in range(128)
msg = msg.encode("utf-8")
send_email.send_email(msg_ext)

#print(msg)