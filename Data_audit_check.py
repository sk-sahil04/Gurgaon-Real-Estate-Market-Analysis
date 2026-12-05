#* Import Libraries
# Data manipulation
from h11 import Data
import pandas as pd
import numpy as np

# Data visualization
import matplotlib.pyplot as py
import seaborn as sns

#! Load Dataset
df = pd.read_csv("gurugram.csv")
df_raw = df.copy()

print("\nFirst 5 Rows:")
print(df.head())

print(f"Total Rows    : {df.shape[0]:,}")
print(f"Total Columns : {df.shape[1]}")

# Check Column Names
print("\nColumn Names: ")
print(df.columns.tolist())

# Check Data Types
print("\nData Types: ")
print(df.dtypes)

# Dataset Information
print("\nDataset Information: ")
print(df.info())


print("\nNumerical Summary:")
print(df.describe())

print("\nRandom Property Listings:")
print(df.sample(5, random_state=42))


#! Data Quality Audit - Missing Data,Duplicates,Errors
#  Missing Values Count
print("\nMissing Values Count :")
print(df.isnull().sum())

#  Missing Values Percentage
print("\nMissing Values Percentage :")
missing_percentage = (
    df.isnull().sum() / len(df) * 100
)
print(missing_percentage.round(2))

# Check Duplicate Rows
print("\nDuplicate Rows Count :")
print(df.duplicated().sum())

print(df[df.duplicated(keep=False)])

# Unique Values per Column
print("\nUnique Values Per Column:")
print(df.nunique())

#* Inspect Categorical Columns
print("\nCategorical Columns:")
print(df["Status"].value_counts(dropna=False))

print(df["Property Type"].value_counts(dropna=False))

print(df["RERA Approval"].value_counts(dropna=False))

print(df["BHK_Count"].value_counts(dropna=False))

# Check Price and Area Formats
print("\nArea Column Format:")
print(df["Area"].head())

print("\nPrice Column Format:")
print(df["Price"].head())

print("\nRate Per Sqft Examples:")
print(df["Rate per sqft"].sample(10, random_state=42))





#todo: Data quality audit-এর findings
# Problem	                        Cleaning action
# 5,283 exact duplicate rows	    Remove duplicates
# Missing values	                Handle according to column importance
# Price stored as text	            Convert to numeric
# Rate-এ comma আছে	               Remove commas
# Column name Socity ভুল	         Rename to society
# Incorrect BHK values	             Extract BHK from description
# Incorrect property type labels	 Correct using description
# Extreme prices	                 Detect and review outliers
