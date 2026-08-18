# Data Dictionary — Retail Sales Performance Dataset

This document defines the schema, field types, descriptions, and business calculation rules for the enterprise retail sales dataset.

## Table Schema Overview

| Field Name | Data Type | Role | Description | Sample Values |
| :--- | :--- | :--- | :--- | :--- |
| **Order ID** | String | Dimension | Unique transaction identifier | `CA-2023-100143`, `US-2024-105210` |
| **Order Date** | Date | Dimension | Date transaction was placed (`YYYY-MM-DD`) | `2023-03-15`, `2025-11-20` |
| **Ship Date** | Date | Dimension | Date order was dispatched (`YYYY-MM-DD`) | `2023-03-18`, `2025-11-23` |
| **Ship Mode** | String | Dimension | Shipping class chosen by customer | `Standard Class`, `Second Class`, `First Class`, `Same Day` |
| **Customer ID** | String | Dimension | Unique customer code | `CG-12520`, `DV-13045` |
| **Customer Name** | String | Dimension | Full name of the customer | `Claire Gute`, `Darrin Van Huff` |
| **Customer Segment**| String | Dimension | Target market classification | `Consumer`, `Corporate`, `Home Office` |
| **Country** | String | Dimension | Country of sale | `United States` |
| **City** | String | Dimension | City of delivery | `Los Angeles`, `Chicago`, `Miami` |
| **State** | String | Dimension | US State of delivery | `California`, `Illinois`, `Florida` |
| **Postal Code** | String | Dimension | 5-digit US Zip Code | `90036`, `60611`, `33133` |
| **Region** | String | Dimension | Geographic sales territory | `West`, `East`, `Central`, `South` |
| **Product ID** | String | Dimension | Stock keeping unit (SKU) | `FUR-BO-10001798`, `TEC-PH-10000576` |
| **Category** | String | Dimension | High-level product line | `Technology`, `Office Supplies`, `Furniture` |
| **Sub-Category** | String | Dimension | Specific product grouping (17 types) | `Phones`, `Copiers`, `Tables`, `Bookcases`, `Binders` |
| **Product Name** | String | Dimension | Full commercial item description | `Apple iPhone 14 Pro 128GB`, `Herman Miller Aeron Chair` |
| **Sales** | Numeric (Float)| Measure | Gross transaction value after discount ($) | `1250.00`, `45.50` |
| **Quantity** | Integer | Measure | Number of units purchased | `1`, `3`, `5` |
| **Discount** | Numeric (Float)| Measure | Percentage discount applied (0.00 - 0.70) | `0.00`, `0.15`, `0.30`, `0.50` |
| **Profit** | Numeric (Float)| Measure | Net profit or loss generated ($) | `185.20`, `-42.10` |
| **Cost Price** | Numeric (Float)| Measure | Total product cost (`Sales - Profit`) | `1064.80`, `87.60` |
| **Unit Cost** | Numeric (Float)| Measure | Cost per individual unit (`Cost Price / Quantity`)| `25.50`, `120.00` |
| **Profit Margin %** | Numeric (Float)| Measure | Percentage profit ratio (`Profit / Sales * 100`) | `14.8%`, `-8.2%` |
| **Fulfillment Days**| Integer | Measure | Days elapsed from order to shipping | `0`, `2`, `5` |
| **Profit Status** | String | Dimension | Financial status classification | `Profitable`, `Loss Making`, `Break Even` |
| **Discount Tier** | String | Dimension | Categorized discount bucket | `No Discount`, `Low (1-15%)`, `Medium (16-30%)`, `High (>30%)` |

---

## Key Business Metrics & Calculated Fields

### 1. Total Sales
$$ \text{Total Sales} = \sum (\text{Sales}) $$

### 2. Total Net Profit
$$ \text{Total Profit} = \sum (\text{Profit}) $$

### 3. Overall Profit Margin %
$$ \text{Profit Margin \%} = \frac{\sum \text{Profit}}{\sum \text{Sales}} \times 100 $$

### 4. Total Orders (Distinct Order Count)
$$ \text{Total Orders} = \text{COUNTD}(\text{Order ID}) $$

### 5. Total Quantity Sold
$$ \text{Total Quantity} = \sum (\text{Quantity}) $$

### 6. Average Order Value (AOV)
$$ \text{AOV} = \frac{\sum \text{Sales}}{\text{COUNTD}(\text{Order ID})} $$
