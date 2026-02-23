import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

titles = []
prices = []

page = 1

while True:
    url = base_url.format(page)
    response = requests.get(url)

    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    if not books:
        break

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text

        titles.append(title)
        prices.append(price)

    page += 1

df = pd.DataFrame({"Title": titles, "Price": prices})
df.to_csv("books_dataset.csv", index=False)

print("Books dataset created successfully!")