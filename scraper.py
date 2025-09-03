import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_products(url):
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    products = []
    for item in soup.select('.product'):  # change selector based on website
        title = item.select_one('.product-title').text.strip()
        price = item.select_one('.product-price').text.strip()
        rating = item.select_one('.product-rating').text.strip()
        description = item.select_one('.product-description').text.strip()
        products.append({
            'Title': title,
            'Price': price,
            'Rating': rating,
            'Description': description
        })
    return products

if __name__ == '__main__':
    url = 'https://example-ecommerce-site.com/products'  # change to actual URL
    data = scrape_products(url)
    df = pd.DataFrame(data)
    df.to_excel('products.xlsx', index=False)
    print("Scraped data saved to products.xlsx")