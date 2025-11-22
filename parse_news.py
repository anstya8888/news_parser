from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin

BASE_URL = "https://iz.ru"

def parse_news():
    with open("page.html", encoding="utf-8") as f:
        soup = BeautifulSoup(f, "html.parser")

    result = {}

    for block in soup.find_all("div", class_="news-block"):
        category_tag = block.find("div", class_="category")
        category = category_tag.text.strip() if category_tag else "Прочее"

        link_tag = block.find("a", class_="news-link")
        if not link_tag:
            continue
        title = link_tag.text.strip()
        href = link_tag.get("href")
        link = urljoin(BASE_URL, href)

        if category not in result:
            result[category] = []

        result[category].append({"title": title, "link": link})

    return result

if __name__ == "__main__":
    news = parse_news()
    print(json.dumps(news, indent=4, ensure_ascii=False))

    with open("output.json", "w", encoding="utf-8") as f:
        json.dump(news, f, indent=4, ensure_ascii=False)