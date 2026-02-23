import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://quotes.toscrape.com/page/{}/"

quotes = []
authors = []

page = 1

while True:
    url = base_url.format(page)
    response = requests.get(url)

    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, "html.parser")
    quote_blocks = soup.find_all("div", class_="quote")

    if not quote_blocks:
        break

    for quote_block in quote_blocks:
        text = quote_block.find("span", class_="text").text
        author = quote_block.find("small", class_="author").text
        quotes.append(text)
        authors.append(author)

    page += 1

df = pd.DataFrame({"Quote": quotes, "Author": authors})
df.to_csv("quotes_dataset_all_pages.csv", index=False)

print("All pages scraped. Dataset created!")