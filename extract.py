import requests

def extract_articles():
    url = 'https://newsapi.org/v2/everything?q=apple&from=2026-06-19&to=2026-06-19&sortBy=popularity&apiKey=bcdbb31cc70441f6884d8e19d0b12602'
    response = requests.get(url)

    data = response.json()

    return data 