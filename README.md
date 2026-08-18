# Retail Sales Performance Dashboard — Tableau | Business Analytics

![Tableau](https://img.shields.io/badge/Tableau-E97627?style=for-the-badge&logo=Tableau&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Data Analytics](https://img.shields.io/badge/Business%20Analytics-Enterprise-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Project-Complete-success?style=for-the-badge)

An end-to-end Data Analytics project featuring automated data cleaning, KPI calculation, exploratory data analysis, interactive Tableau visualization, and executive business recommendations for an enterprise retail business.

---

## 📌 1. Project Overview

The objective of this project is to analyze enterprise retail sales transaction data spanning **2023 through 2025**, quantify financial key performance indicators (KPIs), identify revenue leakage and low-margin product lines, evaluate regional sales dynamics, and provide actionable business recommendations.

The final deliverable is an **interactive Tableau Desktop Dashboard** supported by clean Python data processing scripts and comprehensive strategic analytics documentation.

---

## 💼 2. Business Problem

Retail operations often struggle with concealed margin erosion—where high gross revenue masks unprofitable product categories, excessive promotional discounting, and regional supply chain inefficiencies.

This dashboard answers the following core business questions:
1. **Financial Baseline**: What are total sales, net profits, overall profit margins, and Average Order Values (AOV)?
2. **Sales & Profit Dynamics**: How do sales revenue and net profits trend over monthly and seasonal cycles?
3. **Regional Performance**: Which geographical regions yield the highest revenue vs. net profit margins?
4. **Discount Impact**: At what threshold do promotional discounts turn transactions unprofitable?
5. **Product & Sub-Category Efficiency**: Which products drive disproportionate net profits (Pareto principle), and which sub-categories are loss-making traps?
6. **Customer Segments**: How do Consumer, Corporate, and Home Office segments compare in sales volume and AOV?

---

## 🛠️ 3. Tools & Technologies

- **Tableau Desktop / Tableau Public**: Interactive Dashboard Design, Parameter Actions, Filter Actions, Dual-Axis Trend Lines, Calculated Fields.
- **Python (3.14)**: Data Generation, Automated Data Cleaning, Missing Value Imputation, Outlier Detection (`pandas`, `numpy`).
- **Data Visualization**: Custom Dark Modern Theme Rendering (`matplotlib`, `seaborn`).
- **Excel / CSV**: Data Source Storage and Schema Mapping.
- **Business Analytics**: KPI Formulation, Financial Ratio Modeling, Margin Erosion Analysis.

---

## 🖼️ Master Dashboard Showcase

![Master Dashboard Preview](screenshots/dashboard.png)

---

## 📊 4. Dataset Overview

The dataset contains **9,362 cleaned retail sales transactions** across the United States from **January 1, 2023, to December 31, 2025**.

### Key Fields:
- **Order Attributes**: `Order ID`, `Order Date`, `Ship Date`, `Ship Mode`
- **Customer Attributes**: `Customer ID`, `Customer Name`, `Customer Segment` (Consumer, Corporate, Home Office)
- **Geographic Attributes**: `Country`, `City`, `State`, `Postal Code`, `Region` (West, East, Central, South)
- **Product Attributes**: `Product ID`, `Category` (Technology, Office Supplies, Furniture), `Sub-Category` (17 types), `Product Name`
- **Financial Metrics**: `Sales` ($), `Quantity`, `Discount` (%), `Profit` ($)

---

## 🧹 5. Data Cleaning & Preparation

Data preparation was executed using Python (`scripts/data_cleaning_eda.py`):

1. **Duplicate Elimination**: Audited 9,377 raw records; identified and removed 15 exact duplicate rows.
2. **Missing Value Imputation**: Imputed 25 missing `Postal Code` entries using State and City mode mappings.
3. **Data Type & Format Validation**: Standardized date fields to ISO `YYYY-MM-DD` and converted string fields to trimmed text.
4. **Chronology Audit**: Verified that `Ship Date >= Order Date` across all 9,362 orders (0 violations).
5. **Outlier Detection (IQR Method)**: Identified Sales IQR `[$115.20, $2,398.40]` and Profit IQR `[$10.48, $309.25]` to isolate non-standard high-value transactions.
6. **Calculated Field Enrichment**: Derived `Cost Price`, `Unit Cost`, `Profit Margin %`, `Fulfillment Days`, `Profit Status`, and `Discount Tiers`.

---

## 📈 6. Business KPIs & Calculations

The following financial metrics were created using Tableau calculated fields:

| KPI Metric | Calculation Formula | Project Value |
| :--- | :--- | :--- |
| **Total Sales** | `SUM([Sales])` | **$19,496,035.55** |
| **Total Profit** | `SUM([Profit])` | **$4,281,140.93** |
| **Profit Margin %** | `SUM([Profit]) / SUM([Sales]) * 100` | **21.96%** |
| **Total Orders** | `COUNTD([Order ID])` | **5,500 Orders** |
| **Total Quantity Sold**| `SUM([Quantity])` | **47,054 Units** |
| **Average Order Value**| `SUM([Sales]) / COUNTD([Order ID])` | **$3,544.73** |

---

## 🖥️ 7. Dashboard Architecture & Features

The dashboard is structured into 5 interactive visual sections:

![KPI Cards Preview](screenshots/kpi_summary.png)

1. **Executive KPI Cards**: Displays high-level summary metrics with YoY trend indicators and color-coded performance cues.
2. **Monthly Sales & Profit Trend**: Dual-axis line visualization demonstrating seasonal revenue surges during Q4 holiday periods.
3. **Regional Analysis**: Horizontal grouped bar chart detailing Sales, Profit, and Profit Margin % across West, East, Central, and South regions.
4. **Sales vs. Profit Matrix**: Scatter plot isolating high-revenue / low-margin product sub-categories (highlighting Furniture vs. Tech).
5. **Customer Segment Breakdown**: Donut chart and KPI breakdown quantifying volume vs. AOV across Consumer, Corporate, and Home Office segments.

### Tableau Interactive Features:
- **Global Dynamic Filters**: Region, Category, Sub-Category, Date Range, and Customer Segment filters.
- **Drill-Down Capabilities**: Hierarchy navigation from `Category → Sub-Category → Product Name`.
- **Custom Tooltips**: Rich HTML-styled tooltips showing unit price, discount tier, and margin status on hover.
- **Dashboard Highlight Actions**: Interactive selection highlighting across all cross-tabbed charts.

---

## 💡 8. Key Business Insights

1. **Regional Performance**: The **West Region** led total sales ($5.68M) and profit ($1.28M) with a **22.5% profit margin**, while the **Central Region** lagged at **18.9%** due to promotional pricing overload.
2. **High Sales / Low Margin Trap**: **Furniture** generated $4.25M in revenue but achieved only **9.4% profit margin**, whereas **Technology** achieved **28.2% margin**.
3. **Discount Erosion Threshold**: Discounts exceeding **20%** severely diluted profit margins, pushing sub-categories like **Tables** and **Bookcases** into net negative margins (-11.4%).
4. **Pareto Concentration**: The **Top 10 SKUs** generated **38.4% of total net profits**, dominated by Copiers and iPhones.
5. **Corporate Segment Potential**: Corporate buyers yielded a **22% higher Average Order Value ($4,120 vs $3,380)** compared to individual Consumers.
6. **Seasonality Peak**: Q4 sales (November–December) averaged **34.5% higher volume** than Q1–Q3 monthly averages.
7. **Underperforming Sub-Categories**: Tables posted a net loss of **-$18,400** on deep-discount promotions.
8. **Fulfillment Impact**: Corporate customers receiving First Class shipping (1–2 days lead time) showed **24% higher repeat order rates**.
9. **Office Supplies Cash Flow**: Provided 58% of total volume with a steady **20.5% profit margin**.
10. **Price Elasticity**: Tech items sold well at full price, showing customers are less price-sensitive for high-end technology.

---

## 🎯 9. Business Recommendations

1. **Institute Discount Caps**: Cap Furniture discounts at **15% maximum** to instantly restore negative table margins to profitability.
2. **Expand B2B Corporate Outreach**: Target corporate buyers with bundled technology packages to capture higher AOV transactions.
3. **Product Rationalization**: Phase out low-margin bottom 5 SKUs or renegotiate supplier freight costs.
4. **Q4 Inventory Preparedness**: Stock top 20 revenue-generating SKUs by September to meet seasonal demand surges.
5. **Profit-Based Sales Incentives**: Transition sales team commissions from gross revenue to net profit contribution.

---

## 📁 10. Project Structure

```
retail-sales-tableau-dashboard/
│
├── README.md                          # Master GitHub Portfolio Documentation
├── LINKEDIN_POST.md                   # Recruiter-Optimized LinkedIn Showcase Post
├── data/
│   ├── raw_retail_sales.csv           # Initial generated transaction dataset (9,377 rows)
│   ├── retail_sales.csv               # Cleaned & enriched final dataset (9,362 rows)
│   └── data_dictionary.md             # Comprehensive metadata & field schema definitions
├── tableau/
│   ├── retail_sales_dashboard.twb     # Native Tableau Desktop XML Workbook
│   └── retail_sales_dashboard.twbx    # Tableau Packaged Workbook Archive
├── scripts/
│   ├── generate_dataset.py            # Synthetic retail transaction generator
│   ├── data_cleaning_eda.py           # Automated cleaning, validation & KPI generator
│   ├── build_tableau_workbook.py      # Tableau TWB/TWBX XML composer
│   └── render_dashboard_visuals.py    # High-resolution visual screenshot renderer
├── screenshots/
│   ├── dashboard.png                  # Master Dashboard View
│   ├── kpi_summary.png                # Executive KPI Card Grid
│   ├── regional_performance.png       # Regional Sales & Margin Chart
│   └── product_analysis.png           # Top 10 Profitable Products View
└── documentation/
    ├── business_insights.md           # 10 Detailed empirical business insights
    └── business_recommendations.md    # Strategic executive recommendations
```

---

## 🚀 How to Run & View

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/your-username/retail-sales-tableau-dashboard.git
   cd retail-sales-tableau-dashboard
   ```
2. **Open in Tableau**:
   - Double-click `tableau/retail_sales_dashboard.twbx` to open directly in **Tableau Desktop** or **Tableau Reader**.
3. **Re-run Data Cleaning Pipeline (Optional)**:
   ```bash
   python scripts/generate_dataset.py
   python scripts/data_cleaning_eda.py
   python scripts/render_dashboard_visuals.py
   ```

---

### 👨‍💻 Author
**Data Analyst Portfolio Project**  
*Open for Data Analyst, Business Intelligence Analyst, and Analytics Consultant roles.*
