import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

df = pd.read_csv("kc_house_data.csv")

df = df[['sqft_living', 'bedrooms', 'price', 'zipcode']]

print("სვეტების ტიპები:")
print(df.dtypes)

avg_price_by_city = df.groupby('zipcode')['price'].mean()
print("\nსაშუალო ფასი ZIP კოდებით:")
print(avg_price_by_city.head())

plt.figure(figsize=(8,6))
plt.scatter(df['bedrooms'], df['price'], alpha=0.5)
plt.xlabel('Bedrooms')
plt.ylabel('Price')
plt.title('Bedrooms vs Price')
plt.show()

X = df[['bedrooms', 'sqft_living']]
y = df['price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
print(f"\nMean Squared Error: {mse:.2f}")

print("\nმეორე პროგნოზის მაგალითი (პირველი 5 წყვილი):")
for i in range(5):
    print(f"Bedrooms: {X_test.iloc[i]['bedrooms']}, Sqft: {X_test.iloc[i]['sqft_living']} -> Predicted Price: {y_pred[i]:.2f}, Actual Price: {y_test.iloc[i]}")
