import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#! Task 6 — Exploratory Data Analysis (EDA)
# EDA করার উদ্দেশ্য হলো business questions solve করার আগে dataset-এর distribution, patterns, trends এবং relationships বোঝা।

df = pd.read_csv("gurugram_cleaned.csv")
sns.set_theme(style="whitegrid")

# 6.1 Numerical Analysis
print("\nNumerical Summary:")

print(df[
    ["price_in_crore", "area", "price_per_sqft"]
].describe().round(2))

# এখানে minimum, maximum, mean, median, standard deviation এবং quartiles জানতে পারবে।

#! 6.2 Price Distribution — Histogram
# plt.figure(figsize=(10,6), facecolor='white')

# sns.histplot(
#     data=df,
#     x="price_in_crore",
#     bins=10,
#     color="skyblue"
# )
# plt.title("Distribution of Property Prices")
# plt.xlabel("Price (Crore)")
# plt.ylabel("Number of Properties")
# plt.tight_layout()
# plt.show()
#todo:(0 থেকে ~12 কোটি): প্রায় ১৩,৬০০টিরও বেশি প্রপার্টির দাম ০ থেকে ১২ কোটি টাকার মধ্যে।


#! Property Type Distribution — Count Plot
# plt.figure(figsize=(10,6), facecolor='white')

# sns.countplot(
#     data=df,
#     y="property_type",
#     order=df["property_type"].value_counts().index,
#     # order=df["property_type"].value_counts().index এর সহজ মানে হলো: গ্রাফের বারগুলোকে সবচেয়ে বেশি সংখ্যা থেকে সবচেয়ে কম সংখ্যার (বড় থেকে ছোট) ক্রমানুসারে সাজানো
# # Apartment        9500
# # Builder Floor    3200
# # House/Villa      1300
#     palette="Set2", # color = every color plot
#     # color="red"
# )
# plt.title("Listings by Property Type")
# plt.xlabel("Number of Listings")
# plt.ylabel("Property Type")
# plt.tight_layout()
# plt.show()
#todo : Correlation Analysis — Heatmap 6.4 Correlation Analysis — Heatmap

#!6.4 Correlation Analysis — Heatmap
# একটি জিনিস বাড়লে কি অন্যটিও বাড়ে, নাকি কমে?" (যেমন: ঘরের area বা bhk বাড়লে price_crore কতটা
# (price_crore, area, price_per_sqft, bhk)

# correlation = df[
#     ["price_in_crore", "area", "price_per_sqft", "bhk"]
# ].corr()

# plt.figure(figsize=(8,6), facecolor='white')

# sns.heatmap(
#     correlation,
#     annot=True,
#     cmap="coolwarm",
#     fmt=".2f",
#     vmin=-1, # vmin এবং vmax হলো color scale-এর সীমা। -1 মানে সম্পূর্ণ নেতিবাচক সম্পর্ক, 1 মানে সম্পূর্ণ ধনাত্মক সম্পর্ক, এবং 0 মানে কোনো সম্পর্ক নেই।
#     vmax=1,
#     square=True
# )

# plt.title("Correlation Analysis")
# plt.tight_layout()
# plt.show()

# তোমার দেওয়া Heatmap থেকে মোট ৬টি আলাদা relationship পাওয়া যাচ্ছে।

# Variable Comparison	    Value	Relationship
# Area vs BHK	            0.71	Strong Positive
# Price vs Price per sqft	0.62	Moderate Positive
# Price vs BHK	            0.41	Moderate Positive
# Price vs Area	            0.20	Weak Positive
# Price per sqft vs BHK	    0.12	Weak Positive
# Area vs Price per sqft	-0.00	Nearly Zero

#todo: Strong Positive (0.71)

# একটি বাড়লে অন্যটিও বাড়ার শক্তিশালী প্রবণতা থাকে।
# Example: BHK বাড়লে সাধারণত Area বাড়ে。












            #!  Task 7 — Business Question Analysis
         
# idxmax() - output : সর্বোচ্চ value-এর index label 2

#todo:  Q1. Which is the costliest flat in the dataset?
# flat means Dataset-এ সবচেয়ে দামি apartment কোনটি?

apartment = df[df["property_type"] == "Apartment"]
costliest_flat = apartment.loc[
    apartment["price"].idxmax()   
    ]
# output: costliest_flat = apartments.loc[2]
print("\nCostliest Flat Details:")
print(costliest_flat)
# Business insight:
print("\nBusiness Insight:")
print(f"The costliest flat is a {costliest_flat['bhk']} BHK apartment with an area of {costliest_flat['area']} sqft, priced at {costliest_flat['price_in_crore']} crore.")


#todo : Q2. Which locality has the highest average price?
highest_avg_price_locality = df.groupby("locality")["price_in_crore"].mean()
# groupby("locality") → একই locality-এর property-গুলোকে group করবে।
# ["price"] → Price column select করবে।
print("\nLocality-wise Average Price:")
# print(highest_avg_price_locality)
print(highest_avg_price_locality.sort_values(ascending=False).head(5).round(2))
# Business insight:
print("\nBusiness Insight:")
# Baliawas has the highest average property price of ₹58.33 crore, followed by Sector 42 at ₹50.24 crore.
print(f"The locality with the highest average property price is {highest_avg_price_locality.idxmax()} with an average price of ₹{highest_avg_price_locality.max():.2f} crore.")




#todo: Q3. Which locality has the highest rate per square foot?
highest_rate_per_sqft_locality = df.groupby("locality")["price_per_sqft"].mean()

print("\n higherst_rate_per_sqft_locality:")
print(highest_rate_per_sqft_locality.sort_values(ascending=False).head(5).round(2))





#todo : Q4. Do ready-to-move properties cost more than under-construction properties?

# যেসব property সম্পূর্ণ তৈরি হয়ে গেছে, সেগুলোর দাম কি Under Construction property-এর তুলনায় বেশি?
ready_to_move_avg_price = df[df["status"] == "Ready to move"]["price_in_crore"].mean()
under_construction_avg_price = df[df["status"] == "Under Construction"]["price_in_crore"].mean()

if ready_to_move_avg_price > under_construction_avg_price:
    print("\nBusiness Insight:")
    print(f"Ready-to-move properties have a higher average price of ₹{ready_to_move_avg_price:.2f} crore. ")
elif ready_to_move_avg_price < under_construction_avg_price:
    print("\nBusiness Insight:")
    print(f"Under-construction properties have a higher average price of ₹{under_construction_avg_price:.2f} crore. ")
else:
    print("\nBusiness Insight:")
    print("Both ready-to-move and under-construction properties have the same average price.")




#todo: Q5. Do RERA-approved properties command a price premium?

# RERA-approved property-এর দাম কি Non-RERA-approved property-এর তুলনায় বেশি?
# RERA: Real Estate Regulatory Authority।

rera_approved_avg_price = df[df["rera_approval"] == "Approved"]["price_in_crore"].mean()
non_rera_approved_avg_price = df[df["rera_approval"] == "Not Approved"]["price_in_crore"].mean()

print("\n Business Insight:")
if rera_approved_avg_price > non_rera_approved_avg_price:
    print(f"RERA-approved properties have a higher average price of ₹{rera_approved_avg_price:.2f} crore.")
else:
    print(f"Non-RERA-approved properties have a higher average price of ₹{non_rera_approved_avg_price:.2f} crore.")




#todo : Q6. How does area impact property price?
# Property-এর Area (square feet) বাড়লে তার Price কি বাড়ছে?
# Area এবং Price-এর মধ্যে কতটা relationship রয়েছে?

# 1. Correlation Analysis
area_price_correlation = df["area"].corr(df["price_in_crore"])
print("\nCorrelation between Area and Price:", round(area_price_correlation, 2))

# 0.20 = Weak Positive Correlation
# অর্থাৎ Area বাড়লে Price বাড়ার প্রবণতা রয়েছে, কিন্তু relationship খুব দুর্বল।

filtered_df = df[df["area"] <= 20000]
correlation = filtered_df["area"].corr(filtered_df["price_in_crore"])
print("Correlation:", round(correlation, 2))
# ২০,০০০ sqft পর্যন্ত Property	0.63 — Moderate Positive

# 2. Scatter Plot Visualization
# plt.figure(figsize=(10,6), facecolor='lightyellow')

# sns.scatterplot(
#     data=df,
#     x="area",
#     y="price_in_crore",
#     color="royalblue",
#     alpha=0.6
# )
# plt.title("Relationship Between Area and Property Price")
# plt.xlabel("Area (Sqft)")
# plt.ylabel("Price (Crore)")
# plt.xlim(0, 20000)
# plt.ticklabel_format(style="plain", axis="x")
# plt.tight_layout()
# plt.show()






#todo : Q7. Which BHK configuration is the most expensive base on per square foot price?

bhk_avg_price = df.groupby("bhk")["price_per_sqft"].mean()
print("\nBusiness Insight:")
print(f"The most expensive BHK configuration is {bhk_avg_price.idxmax()} BHK, with an average price of ₹{bhk_avg_price.max():.2f} per sqft.")

# sns.barplot(
#     x=bhk_avg_price.index,
#     # x=[f"{int(i)} BHK" for i in bhk_avg_price.index],
#     y=bhk_avg_price.values,
#     palette="viridis",
#     hue=bhk_avg_price.index
# )
# plt.title("Average Price per Square Foot by BHK")
# plt.xlabel("BHK Configuration")
# plt.ylabel("Average Price per Sqft (₹)")

# plt.tight_layout()
# plt.show()






#todo : Q8. Which property type is the costliest?
# কোন ধরনের property-এর গড় দাম সবচেয়ে বেশি? যেমন Apartment, Villa, Penthouse, Independent House ইত্যাদি।

property_type_avg_price = df.groupby("property_type")["price_per_sqft"].mean()
print("\nBusiness Insight:")
print(f"The costliest property type is {property_type_avg_price.idxmax()}, with an average price of ₹{property_type_avg_price.max():.2f} per sqft.")

# plt.figure(figsize=(10, 6))

# sns.barplot(
#     x=property_type_avg_price.index,
#     y=property_type_avg_price.values,
#     hue=property_type_avg_price.index,
#     palette="viridis",
#     legend=False
# )

# plt.title("Average Price by Property Type")
# plt.xlabel("Property Type")
# plt.xticks(rotation=45)
# plt.tight_layout()
# plt.show()





#todo: Q9. Do certain builders or companies consistently price higher?
# কোনো নির্দিষ্ট Builder বা Real Estate Company কি অন্য Builder-এর তুলনায় সাধারণত বেশি দামে property বিক্রির জন্য listing করে?
# এটি জানার জন্য Builder অনুযায়ী Average Price এবং Median Price বের করব। নির্ভরযোগ্য analysis-এর জন্য Minimum 10 listings রাখব।

builder_price = df.groupby("builder_name")["price_per_sqft"].agg(
    ["mean", "median", "count"]
    ).query("count >= 10")

# builder_price = builder_price[builder_price["count"] >= 10] or count >= 10 both are same output
top_builders = builder_price.sort_values(by="mean", ascending=False).head(10)
print("\nBusiness Insight:")
print(f"{top_builders['mean'].idxmax()} has the highest average property price of ₹{top_builders['mean'].max():.2f} per sqft.")


# plt.figure(figsize=(10, 6))

# sns.barplot(
#     x=top_builders["mean"],
#     y=top_builders.index,
#     hue=top_builders.index,
#     palette="viridis",
#     legend=False
# )

# plt.title("Top 10 Builders by Average Property Price")
# plt.xlabel("Average Price (Crore)")
# plt.ylabel("Builder Name")

# plt.tight_layout()
# plt.show()






#todo : Q10. Are larger homes always more expensive per square foot?
# বড় Area-এর property-তে কি সবসময় প্রতি Square Foot-এর দাম বেশি হয়?
# এটি জানার জন্য area এবং price_per_sqft-এর মধ্যে Correlation Analysis করব।

print("\nCorrelation between Area and Price per Sqft:")
area_price_per_sqft_correlation = df["area"].corr(df["price_per_sqft"])
print("area_price_per_sqft_correlation:", round(area_price_per_sqft_correlation, 2))

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="area",
    y="price_per_sqft",
    color="royalblue",
    alpha=0.6
)   
plt.title("Relationship Between Area and Price per Sqft")
plt.xlabel("Area (Sqft)")
plt.ylabel("Price per Sqft (₹)")

# plt.xlim(0, 20000)
plt.xlim(0, 20000)
plt.ylim(0, 80000)
plt.ticklabel_format(style="plain", axis="both")

plt.tight_layout()
plt.show()














