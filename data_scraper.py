import requests # To get the webpage content
from bs4 import BeautifulSoup # To parse and extract data from HTML
import pandas as pd

url = "https://books.toscrape.com/catalogue/page-1.html"

response = requests.get(url)
response.encoding = "utf-8" # Fix encoding issues (like strange symbols)

soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_="product_pod")

data = []
for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    rating = book.p["class"][1]

    link = book.h3.a["href"].replace("../../../", "")
    full_link = f"https://books.toscrape.com/catalogue/{link}"

    data.append({
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Link": full_link
    })

df = pd.DataFrame(data)

df.to_csv("books.csv", index=False, encoding="utf-8")

print("Scraping complete! Data saved to books.csv")
