# Customer Retention & Unit Economics Analytics

![SQL](https://img.shields.io/badge/SQL-MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-Unit_Economics-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)

An end-to-end data analytics project evaluating customer retention, churn behavior, acquisition efficiency, and post-CAC profitability across 1,500 customers using **SQL, Python, Excel, and Power BI**.

![My Awesome Chart](power%20bi/dashboard%20preview.png)

## Business Problem
Acquiring customers through paid channels can inflate top-line revenue while eroding net profitability if churn is high or discounts cut into margins. This project connects retention behavior with unit economics to answer:
- Which acquisition channels generate positive net profit after Customer Acquisition Cost (`CAC`)?
- Which customer segments drive long-term contribution versus negative unit economics?
- How do retention states (`Active`, `At Risk`, `Churned`) impact overall portfolio value?

## Key Insights
- **Total Portfolio Net Contribution:** **824.41K** generated across **1,500** customers after subtracting acquisition costs.
- **Top Acquisition Channels:** **Organic** (~0.39M) and **Referral** (~0.23M) drive the majority of net profit, outperforming **Social Ads** (~0.11M) and **Paid Search** (~0.09M).
- **Segment Profitability Gap:** **High Value** (~0.64M) and **Mid Tier** (~0.24M) customers carry positive margins, whereas **Discount Seeker** customers produce **negative net contribution** once `CAC` is accounted for.

## Project Workflow & Structure
```text
customer-retention-churn-analytics/
├── data/          # Raw and processed customer/order datasets (1,500 customers)
├── sql/           # Cohort retention and revenue retention SQL queries
├── python/        # Customer summary aggregation and churn hypothesis testing
├── excel/         # CAC lookup and Net Contribution After CAC unit economics model
├── power bi/      # Interactive Power BI report (.pbix) and dashboard preview image
└── README.md      # Project documentation
```

## Tools & Methodology
1. **SQL (`sql/`):** Built cohort and revenue retention queries to track repeat purchasing and customer drop-off over time.
2. **Python (`python/`):** Engineered customer-level summary metrics (`total_orders`, `total_net_revenue`, `total_gross_margin`, `days_inactive`, `retention_status`) and ran statistical tests on churn drivers.
3. **Excel (`excel/`):** Mapped channel-level `CAC` and calculated `Net_Contribution_After_CAC` across segments and acquisition sources.
4. **Power BI (`power bi/`):** Built an interactive executive dashboard featuring KPI cards, channel/segment contribution breakdowns, and a `retention_status` slicer.