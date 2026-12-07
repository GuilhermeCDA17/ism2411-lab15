#Self-assesment 

#1. I believe that someone who had never seen the dataset could understand most of the key findings within 10 seconds because each chart has a clear title and appropriate axis labels. However, I could improve the charts by adding numerical labels to highlight the most important values. This would make it easier for someone to understand the results without having to examine the axes closely.
# Q1: Revenue by regi
#Exercise 1
import pandas as pd
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])


region_revenue = df.groupby("region")["revenue"].sum().reset_index()


region_revenue = region_revenue.sort_values("revenue", ascending=False)

print(region_revenue)

# Q1: 
#Which geographical region generates the most revenue for the company?

plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"],
        color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png", dpi=300)
plt.show()
plt.close()


top_region = region_revenue.iloc[0]["region"]
top_revenue = region_revenue.iloc[0]["revenue"]

print(f"{top_region} generated the highest revenue, totaling ${top_revenue:,.2f}.")

#Exercise 2 

df["month"] = df["order_date"].dt.month


monthly_revenue = df.groupby("month")["revenue"].sum()
monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)

print(monthly_revenue)

# Q2: 

#Which months generate the highest revenue, and are there seasonal patterns?
plt.figure(figsize=(10, 5))

plt.plot(monthly_revenue.index, monthly_revenue.values,
         marker="o", color="steelblue")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")

plt.xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)

plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=300)
plt.show()
plt.close()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()

percentage_above = (
    (peak_revenue - average_revenue) / average_revenue
) * 100

month_name = pd.Timestamp(2025, peak_month, 1).strftime("%B")

print(f"{month_name} had the highest revenue at ${peak_revenue:,.2f}, "
      f"which was {percentage_above:.2f}% above the monthly average.")

#Exercise 3
# Q3: 

#What is the typical order size, and how is revenue distributed across orders?

plt.figure(figsize=(8, 5))

plt.hist(df["revenue"], bins=20,
         color="steelblue", edgecolor="black")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=300)
plt.show()
plt.close()


mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
skewness = df["revenue"].skew()

print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")
print(f"Skewness: {skewness:.2f}")

#The distribution is right-skewed, so the median may better represent a typical order.


#Exercise 4

# Q4: 
#  Which product category generates most revenue for the company

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(category_revenue)

# A horizontal bar chart was chosen because it makes it easy to compare revenue across product categories and read their names.

plt.figure(figsize=(9, 5))

plt.barh(category_revenue.index, category_revenue.values,
         color="seagreen")

plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=300)
plt.show()
plt.close()

top_category = category_revenue.idxmax()
top_category_revenue = category_revenue.max()

print(f"{top_category} generated the most revenue, "
      f"totaling ${top_category_revenue:,.2f}.")

#Exercise 5

sns.set_theme(style="whitegrid")

plt.figure(figsize=(8, 5))

sns.barplot(
    data=region_revenue,
    x="region",
    y="revenue",
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=300)
plt.show()
plt.close()

# Seaborn provides a cleaner visual appearance with gridlines, making it easier to compare revenue between regions. It also allows us to reference column names directly instead of passing separate lists of values.

#Exercise 6

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)


region_summary["average_order_value"] = (
    region_summary["total_revenue"] /
    region_summary["order_count"]
)

print(region_summary)


most_orders = region_summary["order_count"].idxmax()
order_count = region_summary["order_count"].max()


highest_average = region_summary["average_order_value"].idxmax()
average_value = region_summary["average_order_value"].max()

#South has the most orders, with 1,465 orders. And north has the highest average order value, at $454.00.

# Q1: Revenue by region
average_region = region_revenue["revenue"].mean()

region_above_average = (
    (top_revenue - average_region) / average_region
) * 100

print(f"{top_region} generated ${top_revenue:,.2f} in revenue, "
      f"which was {region_above_average:.2f}% above the regional average.")

# Q2: Monthly revenue trend
print(f"{month_name} generated ${peak_revenue:,.2f} in revenue, "
      f"which was {percentage_above:.2f}% above the monthly average.")

# Q3: Order size distribution
difference = ((mean_order - median_order) / median_order) * 100

print(f"The average order size was ${mean_order:,.2f}, "
      f"while the median was ${median_order:,.2f}. "
      f"The mean differed from the median by {difference:.2f}%.")