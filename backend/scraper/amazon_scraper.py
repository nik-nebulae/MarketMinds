import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0"
}

def scrape_product(url):
    res = requests.get(url, headers=headers)
    soup = BeautifulSoup(res.text, "html.parser")

    name = soup.find(id="productTitle").get_text(strip=True)

    price = soup.find("span", {"class": "a-price-whole"})
    price = float(price.text.replace(",", "")) if price else 0

    rating = soup.find("span", {"class": "a-icon-alt"})
    rating = float(rating.text.split()[0]) if rating else 0

    reviews = soup.find(id="acrCustomerReviewText")
    reviews = int(reviews.text.split()[0].replace(",", "")) if reviews else 0

    return {
        "name": name,
        "price": price,
        "rating": rating,
        "reviews": reviews
    }