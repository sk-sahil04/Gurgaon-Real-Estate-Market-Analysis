# Gurgaon Real Estate Market Analysis

An end-to-end data analytics project exploring residential property listings in Gurgaon (Gurugram), India, to identify pricing patterns, market trends and actionable business insights.

**Author:** Sk Sahil

## Project Overview

The objective of this project is to transform raw real estate listing data into meaningful insights that can support buyers, investors and developers in understanding property prices, locality trends, property configurations and listing characteristics.

The workflow covers data inspection, data quality auditing, data cleaning, feature engineering, exploratory data analysis (EDA), business question analysis, data visualization and final recommendations.

## Dataset

- **Source:** [Gurgaon Real Estate Dataset — Kaggle](https://www.kaggle.com/datasets/nikhilmehrahr26/gurgaon-real-estate-dataset?resource=download)
- **Cleaned dataset:** 14,226 property listings
- **Key features:** price, area, locality, BHK, property type, construction status, builder name and RERA approval
- **Engineered features:** price in lakh, price in crore and price per square foot

## Tools & Technologies

| Tool | Purpose |
| --- | --- |
| Python | Data processing and analysis |
| Pandas | Data cleaning, filtering, grouping and aggregation |
| Matplotlib | Data visualization and chart formatting |
| Seaborn | Statistical visualization and correlation analysis |
| Microsoft Excel | Data inspection and selected data-cleaning operations |
| Git & GitHub | Project version control and portfolio presentation |

## Project Workflow

1. **Data inspection and quality audit:** inspect data types, missing values, duplicates and categorical values.
2. **Data cleaning:** standardize the dataset and prepare consistent columns for analysis.
3. **Feature engineering:** calculate price in lakh, price in crore and price per square foot.
4. **Exploratory data analysis:** explore numerical summaries, distributions and correlations.
5. **Business analysis:** answer ten real estate business questions using Pandas.
6. **Data visualization:** generate six professional charts using Matplotlib and Seaborn.
7. **Final insights:** document findings, recommendations and limitations.

## Dataset Summary

| Metric | Value |
| --- | ---: |
| Total listings | 14,226 |
| Average property price | ₹4.00 crore |
| Median property price | ₹2.62 crore |
| Average property area | 2,621.86 sqft |
| Average price per sqft | ₹15,307.58 |
| Median price per sqft | ₹12,412.57 |
| Maximum property price | ₹122.63 crore |

## Key Business Findings

| Business question | Finding |
| --- | --- |
| Costliest flat | 6 BHK apartment in DLF Camellias, Sector 42; 16,500 sqft; ₹122.63 crore |
| Highest average property price by locality | Baliawas — ₹58.33 crore |
| Highest average price per sqft by locality | Sector 42 — ₹55,984.81 |
| Ready-to-move vs under-construction | Ready-to-move listings have the higher average price of ₹4.15 crore |
| RERA approval and pricing | Non-RERA-approved listings have the higher average price of ₹4.08 crore in the unadjusted comparison |
| Relationship between area and total price | Pearson correlation of 0.20 overall and 0.63 for properties up to 20,000 sqft |
| Most expensive BHK by price per sqft | 6 BHK — ₹22,851.37 per sqft |
| Most expensive property type by price per sqft | Villa — ₹17,988.37 per sqft |
| Highest-priced builder-name entry | Vinit tomar — ₹96,274.26 per sqft, among entries with at least 10 valid listings |
| Relationship between area and price per sqft | Larger homes are not always more expensive per sqft; full-dataset linear correlation is close to zero |

The locality rankings shown above reflect the supplied business analysis outputs; listing counts should be verified before interpreting the highest averages. The identity of the top builder-name entry should also be verified, as the column may include sellers or agents.

## Data Visualizations

The visualization script creates the following six charts and saves them as high-resolution PNG files in the `charts/` folder.

| Visualization | Purpose |
| --- | --- |
| [Property Price Distribution](charts/01_price_distribution.png) | Histogram of property prices up to the 99th percentile |
| [Top 10 Localities by Price per Sqft](charts/02_top_localities.png) | Compare average rates for localities with at least 10 valid listings |
| [Property Price Distribution by BHK](charts/03_bhk_distribution.png) | Compare price distributions and potential outliers |
| [Area vs Property Price](charts/04_area_vs_price.png) | Examine the relationship for properties up to 20,000 sqft |
| [Correlation Heatmap](charts/05_correlation_heatmap.png) | Identify linear relationships among numerical variables |
| [Property Type Distribution](charts/06_property_type_distribution.png) | Compare listing counts across property types |

## Business Recommendations

- Compare similar properties within the same locality using total price and price per square foot.
- Consider the median price and number of valid listings alongside the average when comparing localities or builder-name entries.
- Investigate unusually large area values and extreme price-per-square-foot values before drawing conclusions.
- Independently verify property details and RERA registration.
- Use additional rental, transaction and historical market data for more comprehensive market analysis.

## Limitations

- The dataset represents listed asking prices rather than confirmed transaction prices.
- Extreme values and groups with few listings can affect average prices and correlation.
- The analysis is descriptive; correlation does not establish causation.
- Property and builder identities, as well as RERA status, should be validated against appropriate sources.

See [Final Insights & Recommendations](final_insights.md) for the detailed report.

## Project Structure

```text
Gurgaon-Real-Estate-Market-Analysis/
├── charts/
├── data_audit_check.py
├── Data_Cleaning.py
├── business_analysis.py
├── Data_Visualization.py
├── final_insights.md
├── gurugram.csv
├── gurugram_cleaned.csv
├── README.md
├── requirements.txt
└── .gitignore
```

The two CSV files are local working datasets. They should only be redistributed if the applicable dataset terms permit it.

## How to Run the Project

1. Install Python, then open a terminal in the project folder.

2. Install the required libraries:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Download the original dataset from the Kaggle link above and place it in the project folder as `gurugram.csv`. If necessary, rename the downloaded CSV to match the name expected by the scripts. Reproduce any manual cleaning steps documented in your project.

4. Run the scripts in order:

   ```bash
   python data_audit_check.py
   python Data_Cleaning.py
   python business_analysis.py
   python Data_Visualization.py
   ```

5. Ensure that `gurugram_cleaned.csv` has been created before running the analysis and visualization scripts. Generated charts will be saved in `charts/`.

## Conclusion

This project demonstrates practical skills in data cleaning, exploratory data analysis, statistical analysis, data visualization and business-oriented reporting. It highlights how Python can be used to turn real estate listing data into clear, interpretable insights.
