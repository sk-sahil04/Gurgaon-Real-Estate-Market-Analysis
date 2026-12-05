import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

#! Task 8 — Data Visualization

df = pd.read_csv("gurugram_cleaned.csv")

sns.set_theme(style="whitegrid")

# Create folder for saving charts
os.makedirs("charts", exist_ok=True)


#todo: 8.1 Property Price Distribution — Histogram

price_limit = df["price_in_crore"].quantile(0.99)

price_data = df[df["price_in_crore"] <= price_limit]

plt.figure(figsize=(12, 6), facecolor="white")

sns.histplot(
    data=price_data,
    x="price_in_crore",
    bins=30,
    kde=True,
    color="steelblue",
    edgecolor="white",
    alpha=0.8
)

plt.title("Distribution of Property Prices (Up to 99th Percentile)",
          fontsize=16, fontweight="bold", pad=15)

plt.xlabel("Property Price (Crore)", fontsize=12)
plt.ylabel("Number of Properties", fontsize=12)

sns.despine()
plt.tight_layout()
plt.savefig("charts/01_price_distribution.png", dpi=300)
plt.show()



#todo: 8.2 Top 10 Localities by Price per Sqft — Bar Plot

locality_price = df.groupby("locality")["price_per_sqft"].agg(
    ["mean", "count"]
).query("count >= 10")

top_localities = locality_price.sort_values(
    by="mean", ascending=False
).head(10)

plt.figure(figsize=(12, 7), facecolor="white")

ax = sns.barplot(
    x=top_localities["mean"],
    y=top_localities.index,
    hue=top_localities.index,
    palette="viridis",
    legend=False
)

# Display price on each bar
for container in ax.containers:
    ax.bar_label(container, fmt="₹%.0f", padding=5)

ax.margins(x=0.20)

plt.title("Top 10 Localities by Average Price per Sqft",
          fontsize=16, fontweight="bold", pad=15)

plt.xlabel("Average Price per Sqft (₹)", fontsize=12)
plt.ylabel("Locality", fontsize=12)

sns.despine()
plt.tight_layout()
plt.savefig("charts/02_top_localities.png", dpi=300)
plt.show()



#todo: 8.3 Property Price Distribution by BHK — Box Plot

bhk_order = sorted(df["bhk"].dropna().unique())

plt.figure(figsize=(12, 6), facecolor="white")

sns.boxplot(
    data=df,
    x="bhk",
    y="price_in_crore",
    order=bhk_order,
    hue="bhk",
    palette="Set2",
    legend=False,
    showfliers=True,
    width=0.6
)

plt.xticks(
    range(len(bhk_order)),
    [f"{int(i)} BHK" for i in bhk_order],
    rotation=45
)

plt.title("Property Price Distribution by BHK",
          fontsize=16, fontweight="bold", pad=15)

plt.xlabel("BHK Configuration", fontsize=12)
plt.ylabel("Property Price (Crore)", fontsize=12)

sns.despine()
plt.tight_layout()
plt.savefig("charts/03_bhk_distribution.png", dpi=300)
plt.show()



#todo: 8.4 Relationship Between Area and Price — Scatter Plot

filtered_df = df[df["area"] <= 20000]

correlation = filtered_df["area"].corr(
    filtered_df["price_in_crore"]
)

plt.figure(figsize=(12, 6), facecolor="white")

sns.scatterplot(
    data=filtered_df,
    x="area",
    y="price_in_crore",
    color="royalblue",
    alpha=0.5,
    s=40,
    edgecolor="white"
)

plt.title(f"Area vs Property Price (Correlation: {correlation:.2f})",
          fontsize=16, fontweight="bold", pad=15)

plt.xlabel("Area (Sqft)", fontsize=12)
plt.ylabel("Property Price (Crore)", fontsize=12)

plt.xlim(0, 20000)
plt.xticks(range(0, 20001, 2500))
plt.ticklabel_format(style="plain", axis="both")

sns.despine()
plt.tight_layout()
plt.savefig("charts/04_area_vs_price.png", dpi=300)
plt.show()



#todo: 8.5 Correlation Analysis — Heatmap

correlation_matrix = df[
    ["price_in_crore", "area", "price_per_sqft", "bhk"]
].corr()

plt.figure(figsize=(9, 7), facecolor="white")

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    vmin=-1,
    vmax=1,
    square=True,
    linewidths=1,
    linecolor="white",
    annot_kws={"size": 12}
)

plt.title("Real Estate Correlation Analysis",
          fontsize=16, fontweight="bold", pad=15)

plt.xticks(rotation=30)
plt.yticks(rotation=0)

plt.tight_layout()
plt.savefig("charts/05_correlation_heatmap.png", dpi=300)
plt.show()



#todo: 8.6 Property Type Distribution — Count Plot

plt.figure(figsize=(12, 6), facecolor="white")

ax = sns.countplot(
    data=df,
    y="property_type",
    order=df["property_type"].value_counts().index,
    hue="property_type",
    palette="Set2",
    legend=False
)

# Display total listings on each bar
for container in ax.containers:
    ax.bar_label(container, fmt="%d", padding=5)

ax.margins(x=0.15)

plt.title("Property Listings by Property Type",
          fontsize=16, fontweight="bold", pad=15)

plt.xlabel("Number of Listings", fontsize=12)
plt.ylabel("Property Type", fontsize=12)

sns.despine()
plt.tight_layout()
plt.savefig("charts/06_property_type_distribution.png", dpi=300)
plt.show()


print("\nAll 6 Visualizations Created Successfully!")