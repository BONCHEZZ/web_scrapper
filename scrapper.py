import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url)

print(response.status_code)

soup = BeautifulSoup(response.content, "html.parser")
print (soup.title.text)

books = soup.find_all("article", class_="product_pod")

print(len(books))
#Extract one book
book= books[0]
title=book.h3.a["title"]
print(title)

price=book.find("p", class_="price_color").text
print(price)

rating=book.find("p")["class"][1]
print(rating)

#extract availability
availability=book.find("p", class_="instock availability").text.strip()
print(availability)

#Extarct al books in the library
books_data = []

for book in books:

    title = book.h3.a["title"]

    price = book.find(
        "p",
        class_="price_color"
    ).text

    rating = book.find(
        "p",
        class_="star-rating"
    )["class"][1]

    availability = book.find(
        "p",
        class_="instock availability"
    ).text.strip()

    books_data.append(
        [title, price, rating, availability]
    )

print(books_data[:3])

df = pd.DataFrame(
    books_data,
    columns=["Title", "Price", "Rating", "Availability"]
)
df.to_csv("books.csv", index=False)