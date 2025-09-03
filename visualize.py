import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel('products.xlsx')

# Convert price and rating to numeric (strip symbols first)
df['Price'] = df['Price'].str.replace('[^\d.]', '', regex=True).astype(float)
df['Rating'] = df['Rating'].str.extract(r'(\d+\.\d+)').astype(float)

plt.figure(figsize=(10,5))
sns.scatterplot(x='Price', y='Rating', data=df)
plt.title('Product Ratings vs Price')
plt.xlabel('Price')
plt.ylabel('Rating')
plt.show()