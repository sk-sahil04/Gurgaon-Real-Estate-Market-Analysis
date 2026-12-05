# Gurgaon Real Estate Market Analysis

## Task 9 — Final Insights & Recommendations

**Prepared by:** Sk Sahil  
**Tools:** Python, Pandas, Matplotlib and Seaborn  
**Dataset:** gurugram_cleaned.csv  
**Source of findings:** Numerical summary and business analysis outputs supplied by the author.

## 1. Executive Summary

This project examines 14,226 residential property listings in Gurgaon to understand pricing patterns, locality differences, property characteristics and relationships between key numerical variables. The analysis identifies the highest-priced listings and compares average prices by locality, construction status, RERA status, BHK configuration, property type and builder name.

## 2. Dataset Overview

| Metric | Result |
|---|---:|
| Total property listings | 14,226 |
| Average property price | ₹4.00 crore |
| Median property price | ₹2.62 crore |
| Minimum property price | ₹0.01 crore |
| Maximum property price | ₹122.63 crore |
| Average property area | 2,621.86 sqft |
| Median property area | 2,015 sqft |
| Average price per square foot | ₹15,307.58 |
| Median price per square foot | ₹12,412.57 |

The average property price is higher than the median, suggesting a right-skewed price distribution in which higher-priced listings influence the average.

## 3. Key Findings

### Q1. Costliest apartment

The costliest apartment is a 6 BHK property in DLF Camellias, Sector 42, with an area of 16,500 sqft and a listed price of ₹122.63 crore. Its calculated price per square foot is ₹74,321.21.

### Q2. Locality with the highest average property price

Baliawas has the highest observed average property price of ₹58.33 crore, followed by Sector 42 at ₹50.24 crore. These figures should be interpreted alongside listing counts, since the supplied ranking does not establish a minimum sample size.

| Locality | Average price (₹ crore) |
|---|---:|
| Baliawas | 58.33 |
| Sector 42 | 50.24 |
| Beverly Park | 19.54 |
| Aralias Drive | 16.37 |
| Golf Course Road | 14.75 |

### Q3. Locality with the highest average rate per square foot

Sector 42 recorded the highest observed average rate of ₹55,984.81 per sqft, followed by Sector 113 at ₹52,391.20 per sqft. The supplied output does not confirm that a minimum listing-count filter was applied.

| Locality | Average price per sqft (₹) |
|---|---:|
| Sector 42 | 55,984.81 |
| Sector 113 | 52,391.20 |
| Sector 114 | 33,275.74 |
| Sector 53 | 29,185.58 |
| Sector 54 | 28,097.39 |

### Q4. Ready-to-move versus under-construction properties

Ready-to-move properties have a higher average listed price of ₹4.15 crore than under-construction properties in the dataset. The comparison is descriptive and does not establish that construction status causes the price difference.

### Q5. RERA approval and property pricing

Non-RERA-approved listings have the higher observed average price of ₹4.08 crore. The unadjusted comparison does not show a price premium for RERA-approved listings. Differences in locality, property size, property type and other characteristics may affect the result. RERA status should be verified independently rather than inferred from price.

### Q6. Impact of area on property price

Property area and total price have a weak positive Pearson correlation of 0.20 across the complete dataset. Among properties with an area of up to 20,000 sqft, the correlation increases to 0.63, indicating a moderate positive linear relationship. Extreme area values may influence the full-dataset correlation. The filtered and full-dataset results should be reported separately.

### Q7. Most expensive BHK configuration by price per square foot

6 BHK properties have the highest average price per square foot of ₹22,851.37. This ranking concerns price per sqft, not total property price.

### Q8. Costliest property type by price per square foot

Villas have the highest average price per square foot of ₹17,988.37 among the property types examined. This result is based on the rate per sqft rather than the total price.

### Q9. Higher-priced builder or company names

The builder_name entry “Vinit tomar” has the highest average price per square foot of ₹96,274.26 among entries with at least 10 valid listings, according to the supplied analysis method. The identity of this entry should be verified before describing it as a developer or real estate company. A high mean alone does not establish consistently higher prices; median prices, price distributions and comparable localities should also be evaluated.

### Q10. Are larger homes always more expensive per square foot?

No. The earlier correlation heatmap showed a near-zero linear correlation between area and price per square foot (rounded to -0.00). The scatter plot also shows substantial price variation at similar areas. Larger homes can have lower per-square-foot rates than smaller homes, so area alone does not determine the rate.

## 4. Data Quality and Outliers

- The maximum recorded area is 958,320 sqft, while the median is 2,015 sqft.
- The highest recorded price per square foot is ₹310,000.
- Extreme observations should be checked against the original listing details before being treated as data errors or removed.
- The histogram visualization uses the price range up to the 99th percentile, and the area-versus-price scatter plot uses properties up to 20,000 sqft. These visualization filters do not alter the original dataset.

## 5. Business Recommendations

### For Buyers

- Compare the price per square foot of similar properties in the same locality.
- Consider total price, property area, BHK, construction status and other relevant property features together.
- Independently verify RERA registration and other listing details.

### For Investors

- Evaluate locality-wise median prices and listing counts alongside mean prices.
- Investigate rental demand, actual transaction prices and historical trends using suitable additional data.
- Compare similar property types and configurations rather than relying on area or asking price alone.

### For Builders and Developers

- Benchmark pricing against comparable properties in the same locality and property category.
- Study price distributions and inventory characteristics before changing pricing strategies.
- Investigate whether higher-priced groups remain higher-priced after controlling for property features.

### For Data Quality Improvement

- Validate unusually large areas and extreme price-per-square-foot values against the source records.
- Standardize builder and company names, and distinguish actual developers from sellers or agents.
- Retain unknown RERA statuses separately where the source does not establish an approval status.
- Use a minimum number of valid listings before interpreting group rankings.

## 6. Limitations

- The dataset represents listed asking prices, not confirmed sale prices.
- Average prices can be affected by outliers and small groups.
- The precise average prices of the under-construction and RERA-approved comparison groups were not supplied; therefore, the exact price differences are not reported.
- The analysis is descriptive, and observed relationships do not establish causation.
- Builder and locality rankings are based on the supplied outputs; individual company identities and listing counts require validation.

## 7. Conclusion

The Gurgaon Real Estate Market Analysis project demonstrates how cleaned property listing data can be converted into meaningful business insights through Python, Pandas, Matplotlib and Seaborn. The findings show considerable price differences across localities, property configurations and listing characteristics. Combining comparable property data, reliable sample sizes, robust statistics and careful data validation can support better-informed real estate decisions.
