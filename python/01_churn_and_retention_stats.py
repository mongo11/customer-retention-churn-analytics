import pandas as pd
import numpy as np
from scipy import stats

# 1. Load CSV files from the data/ folder
customers = pd.read_csv("data/customers.csv")
orders = pd.read_csv("data/orders.csv")

# 2. Join orders with customer details and aggregate to 1 row per customer
merged = orders.merge(customers, on="customer_id", how="left")

cust_summary = (
    merged.groupby(["customer_id", "acquisition_channel", "segment", "signup_date"], as_index=False)
    .agg(
        total_orders=("order_id", "count"),
        total_net_revenue=("net_revenue", "sum"),
        total_gross_margin=("gross_margin", "sum"),
        last_order_date=("order_date", "max")
    )
)

# 3. Flag repeat buyers (more than 1 order) and inactive days as of 2026-06-30
cust_summary["is_repeat"] = (cust_summary["total_orders"] > 1).astype(int)
cust_summary["days_inactive"] = (
    pd.Timestamp("2026-06-30") - pd.to_datetime(cust_summary["last_order_date"])
).dt.days

# 4. Classify customers into Active, At Risk, or Churned
cust_summary["retention_status"] = np.where(
    cust_summary["days_inactive"] > 120, "Churned",
    np.where(cust_summary["days_inactive"] > 60, "At Risk", "Active")
)

# 5. Print repeat rate by segment and acquisition channel
print("Repeat Rate by Segment (%):")
print((cust_summary.groupby("segment")["is_repeat"].mean() * 100).round(1))

print("\nRepeat Rate by Channel (%):")
print((cust_summary.groupby("acquisition_channel")["is_repeat"].mean() * 100).round(1))

# 6. Chi-square test: Is segment significantly related to repeat purchase?
contingency = pd.crosstab(cust_summary["segment"], cust_summary["is_repeat"])
chi2, p_chi2, dof, _ = stats.chi2_contingency(contingency)
print(f"\nChi-Square Test (Segment vs Repeat): chi2 = {chi2:.2f}, p-value = {p_chi2:.4e}")

# 7. Mann-Whitney U test: Do repeat customers generate higher revenue than one-time buyers?
repeat_rev = cust_summary[cust_summary["is_repeat"] == 1]["total_net_revenue"]
onetime_rev = cust_summary[cust_summary["is_repeat"] == 0]["total_net_revenue"]
u_stat, p_u = stats.mannwhitneyu(repeat_rev, onetime_rev, alternative="two-sided")
print(f"Mann-Whitney Test (Revenue): U = {u_stat:.0f}, p-value = {p_u:.4e}")
print(f"Median Revenue -> Repeat: {repeat_rev.median():.2f} | One-Time: {onetime_rev.median():.2f}")

# 8. Save customer summary CSV for Excel and Power BI
cust_summary.to_csv("data/customer_retention_summary.csv", index=False)
print("\nSaved data/customer_retention_summary.csv")