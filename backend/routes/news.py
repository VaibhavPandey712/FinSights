import requests
import os

NEWS_API_KEY = "YOUR_NEWSAPI_KEY"

def get_company_news(company):
    url = f"https://newsapi.org/v2/everything?q={company}&language=en&apiKey={NEWS_API_KEY}"
    res = requests.get(url).json()
    articles = res.get("articles", [])[:5]
    return [{"title": a["title"], "url": a["url"]} for a in articles]
