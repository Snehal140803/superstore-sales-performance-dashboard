import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

category_sales = df.groupby("Category")["Sales"].sum()

ax = category_sales.plot(kind="bar")

for container in ax.containers:
    ax.bar_label(container)

plt.title("Sales by Category")
plt.ylabel("Sales")
plt.show()