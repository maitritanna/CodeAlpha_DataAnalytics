import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("books_dataset.csv")
df.head()

print("Rows and Columns:", df.shape)

df.info()

df.describe(include='all')

df.isnull().sum()

df["Price"].head()

df["Price"] = (
    df["Price"]
    .str.replace("Â£", "", regex=False)
    .astype(float)
)

df.head()

print("Average Price:", df["Price"].mean())

print(df["Rating"].value_counts())

df[df["Price"] == df["Price"].max()]

plt.figure(figsize=(8,5))
plt.hist(df["Price"], bins=10)
plt.title("Book Price Distribution")
plt.xlabel("Price")
plt.ylabel("Count")
plt.show()

df["Rating"].value_counts().plot(kind="bar")

plt.title("Book Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.show()

top_books = df.sort_values(
    by="Price",
    ascending=False
).head(10)

plt.figure(figsize=(10,5))

plt.barh(
    top_books["Title"],
    top_books["Price"]
)

plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price")

plt.show()