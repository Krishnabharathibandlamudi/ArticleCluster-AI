import requests
from bs4 import BeautifulSoup
import os

def scrape_icc_articles():
    url = "https://www.icc-cricket.com/news"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = []
    
    for link in soup.find_all("a", href=True)[:20]:
        try:
            article_url = "https://www.icc-cricket.com" + link["href"]
            res = requests.get(article_url)
            art_soup = BeautifulSoup(res.text, "html.parser")

            paragraphs = art_soup.find_all("p")
            text = " ".join([p.get_text() for p in paragraphs])

            if len(text) > 200:
                articles.append(text)

        except:
            continue

    os.makedirs("data/raw", exist_ok=True)

    with open("data/raw/articles.txt", "w", encoding="utf-8") as f:
        for art in articles:
            f.write(art + "\n\n")

    return articles