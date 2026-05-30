import requests
from bs4 import BeautifulSoup
import pandas as pd

# Website URL
base_url = "https://books.toscrape.com/catalogue/page-{}.html"

# Empty list to store data
books_data = []

# Loop through multiple pages
for page in range(1, 6):

    print(f"Scraping Page {page}...")

    # Send request
    url = base_url.format(page)
    response = requests.get(url)

    # Check request status
    if response.status_code != 200:
        print(f"Failed to fetch page {page}")
        continue

    # Parse HTML
    soup = BeautifulSoup(response.text, "lxml")

    # Find all book containers
    books = soup.find_all("article", class_="product_pod")

    # Extract data
    for book in books:

        # Book title
        title = book.h3.a["title"]

        # Price
        price = book.find("p", class_="price_color").text

        # Rating
        rating = book.p["class"][1]

        # Availability
        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        # Store in dictionary
        books_data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })

# Create DataFrame
df = pd.DataFrame(books_data)

# Save to CSV
df.to_csv("books_dataset.csv", index=False)

# Display first 10 rows
print("\nScraping Completed Successfully!\n")
print(df.head(10))