# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("gurugram.csv")

# Preserve original dataset
df_raw = df.copy()


#! Task 4.1 — Standardize Column Names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print("\nStandardized Column Names:")
print(df.columns.tolist())
# df["Property Type"] to df["property_type"] aming convention-কে snake_case বলা হয়।

# Standardize Column Names
df.rename(columns={
    "socity": "society",
    "property_type": "description",
    "flat_type": "reported_flat_type",
    "bhk_count": "reported_bhk",
    "rate_per_sqft": "reported_rate_per_sqft"
}, inplace=True)









#Categorical columns-এ extra spaces remove করা
categorical_columns = df.select_dtypes(include=['object', 'string']).columns
for con in categorical_columns:
    df[con] = df[con].str.strip()
print("\nCategorical Columns after removing extra spaces:")
print(df[categorical_columns].head())
print(df.dtypes)

#! Remove Duplicate Rows
df = df.drop_duplicates().copy()
# print(df.duplicated().sum())
# print(df.shape)


#! Fix Incorrect Data Types
df["price"] = pd.to_numeric(df["price"],errors='coerce')
# Rate column-এর ক্ষেত্রে:
df["reported_rate_per_sqft"] = pd.to_numeric(
    df["reported_rate_per_sqft"].str.replace(",", ""),
    errors="coerce"
)
# Before (string)	After (number)
# "9,450"	              9450
# "20,000"	              20000
# "2,20,000"	          220000

#! 4.4 Handle Missing Values
# Price, area, description এবং locality আমাদের analysis-এর জন্য গুরুত্বপূর্ণ।
df = df.dropna(subset=[
    "price",
    "area",
    "description",
    "locality"
])

#todo: Status বা RERA missing থাকলে অনুমান করে value বসাব না।
df["status"] = df["status"].fillna("Unknown")

df["rera_approval"] = df["rera_approval"].fillna("Unknown")

df["society"] = df["society"].fillna("Unknown")

# Identify Hidden Missing Values - NaN, None, "N/A", " ", "NA", "na", "null", "NULL"

# print(df.isnull().sum())
df = df.replace(["N/A", " ", "NA", "na", "null", "NULL"], np.nan)

print("\nMissing Values after replacement:")
print(df.isnull().sum())
print(df.head(10))


# 4.7 Remove Invalid Numerical Values
df = df[
    (df["price"] > 0) &
    (df["area"] > 0)
].copy()

# 5.1 Price in Lakh and Crore
df["price_in_lakh"] = df["price"] / 100000
df["price_in_crore"] = df["price"] / 10000000

# 5.2 Calculate Price per Square Foot
df["price_per_sqft"] = df["price"] / df["area"]



#! outoff syllabus

# 4.8 Correct Property Type
# এই project-এর একটি গুরুত্বপূর্ণ বাস্তব data cleaning problem।

# উদাহরণ:
# Description	           Reported type	Correct type
# 4 BHK Independent Floor	  Plot	   Floor
# 3 BHK Apartment	          Plot	Apartment
# Residential Plot	          Plot	Plot

df["property_type"] = "Other"

patterns = {
    "Apartment": r"^(?:\d+ BHK Apartment|\d+ RK Studio Apartment)",
    "Floor": r"^\d+ BHK Independent Floor",
    "Plot": r"^Residential Plot",
    "Villa": r"^\d+ BHK Villa",
    "House": r"^\d+ BHK Independent House",
    "Penthouse": r"^\d+ BHK Penthouse"
}

for label, pattern in patterns.items():
    df.loc[
        df["description"].str.contains(
            pattern,
            case=False,
            na=False
        ),
        "property_type"
    ] = label

# Correct BHK Configuration
df["bhk"] = pd.to_numeric(
    df["description"].str.extract(
        r"^(\d+)\s+BHK\b",
        expand=False
    ),
    errors="coerce"
).astype("Int64")



# Save Cleaned Dataset
df.reset_index(drop=True, inplace=True)
df.to_csv("gurugram_cleaned.csv", index=False)



