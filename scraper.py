import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"
response = requests.get(url)
print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_="product_pod")

print("Books found:", len(books))

book_data = []

for book in books:

    title = book.h3.a["title"]

    price = book.find("p", class_="price_color").text

    availability = book.find(
        "p",
        class_="instock availability"
    ).text.strip()

    rating = book.p["class"][1]

    book_data.append([
        title,
        price,
        rating,
        availability
    ])

    df = pd.DataFrame(
    book_data,
    columns=[
        "Title",
        "Price",
        "Rating",
        "Availability"
    ]
)

df.head()

df.to_csv(
    "books_dataset.csv",
    index=False
)

print("Dataset Saved Successfully!")

df