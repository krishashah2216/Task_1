import pandas as pd

df = pd.read_excel('products.xlsx')

def search_products(query):
    results = df[df['Title'].str.contains(query, case=False, na=False)]
    return results

if __name__ == '__main__':
    query = input("Enter product search term: ")
    matches = search_products(query)
    print(matches)