import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

age = np.random.randint(18, 60, 50)
income = np.random.randint(500, 5000, 50)

df = pd.DataFrame({
    "age": age,
    "income": income
})

plt.scatter(df["age"], df["income"])
plt.title("Age vs Income")
plt.xlabel("Age")
plt.ylabel("Income")
plt.show()

df["spending"] = np.random.randint(100, 3000, 50)

plt.scatter(df["age"], df["spending"])
plt.title("Age vs Spending")
plt.xlabel("Age")
plt.ylabel("Spending")
plt.show()
