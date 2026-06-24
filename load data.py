import pandas as pd

df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

print("Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())
print("\nTotal Sales:")
print(df["Sales"].sum())

print("\nTotal Profit:")
print(df["Profit"].sum())

print("\nTotal Orders:")
print(df["Order ID"].nunique())

print("\nTotal Customers:")
print(df["Customer ID"].nunique())

# Sales by Category

category_sales = df.groupby("Category")["Sales"].sum()

print(category_sales)


# Profit by Category

category_profit = df.groupby("Category")["Profit"].sum()

print(category_profit)


# Sales by Region

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales)


top_products = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False)

print(top_products.head(10))

top_customers = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False)

print(top_customers.head(10))


loss_category = df.groupby("Sub-Category")["Profit"].sum().sort_values()

print(loss_category.head(10))

discount_profit = df.groupby("Discount")["Profit"].mean()

print(discount_profit)


profit_margin = (
    df.groupby("Category")[["Sales", "Profit"]]
    .sum()
)

profit_margin["Profit_Margin_%"] = (
    profit_margin["Profit"] / profit_margin["Sales"]
) * 100

print(profit_margin)