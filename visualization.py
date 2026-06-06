import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("books_dataset.csv")
df.head()

print(df.dtypes)

import matplotlib.pyplot as plt

rating_counts = df["Rating"].value_counts()

plt.figure(figsize=(8,5))
rating_counts.plot(kind='bar')

plt.title("Distribution of Book Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.show()

plt.figure(figsize=(8,5))

plt.hist(df["Price"], bins=10)

plt.title("Book Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.show()

top_books = df.sort_values(
    by="Price",
    ascending=False
).head(10)

plt.figure(figsize=(10,6))

plt.barh(
    top_books["Title"],
    top_books["Price"]
)

plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")

plt.show()

availability_counts = df["Availability"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    availability_counts,
    labels=availability_counts.index,
    autopct="%1.1f%%"
)

plt.title("Book Availability")

plt.show()

