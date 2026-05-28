"""
HCP Segmentation Model — DrugX Launch
Author: Kiran Kumari | NIT Jamshedpur

RFM-style segmentation classifying Healthcare Professionals (HCPs)
into Tier A / B / C based on prescribing behavior, specialty, and geography.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ── Simulate HCP Dataset ───────────────────────────────────────────────────────
np.random.seed(42)
n = 200

specialties = ["Endocrinologist", "Diabetologist", "General Physician", "Internist"]
territories = [f"T{str(i).zfill(2)}" for i in range(1, 13)]
city_types  = ["Metro", "Tier-2", "Tier-3"]

df = pd.DataFrame({
    "hcp_id":      [f"HCP{str(i).zfill(4)}" for i in range(1, n + 1)],
    "territory":   np.random.choice(territories, n),
    "specialty":   np.random.choice(specialties, n, p=[0.15, 0.25, 0.45, 0.15]),
    "city_type":   np.random.choice(city_types, n, p=[0.30, 0.45, 0.25]),
    "monthly_rx":  np.random.randint(5, 150, n),
    "months_active": np.random.randint(3, 24, n),
})

# ── Scoring Logic ──────────────────────────────────────────────────────────────

# 1. Rx Volume Score (normalized 1–5)
df["rx_score"] = pd.qcut(df["monthly_rx"], q=5, labels=[1, 2, 3, 4, 5]).astype(int)

# 2. Specialty Score
specialty_map = {
    "Endocrinologist": 5,
    "Diabetologist":   4,
    "Internist":       3,
    "General Physician": 2
}
df["specialty_score"] = df["specialty"].map(specialty_map)

# 3. Geography Score
geo_map = {"Metro": 3, "Tier-2": 2, "Tier-3": 1}
df["geo_score"] = df["city_type"].map(geo_map)

# 4. Composite Score
df["composite_score"] = (df["rx_score"] * 0.5 +
                          df["specialty_score"] * 0.3 +
                          df["geo_score"] * 0.2)

# ── Tier Assignment ────────────────────────────────────────────────────────────
def assign_tier(score):
    if score >= 3.5:
        return "Tier A"
    elif score >= 2.5:
        return "Tier B"
    else:
        return "Tier C"

df["tier"] = df["composite_score"].apply(assign_tier)

# ── Summary ────────────────────────────────────────────────────────────────────
print("=" * 55)
print("       HCP SEGMENTATION RESULTS — DrugX Launch")
print("=" * 55)
print(f"\nTotal HCPs Analyzed: {len(df)}")
print("\nTier Distribution:")
print(df["tier"].value_counts().to_string())
print("\nAvg Monthly Rx by Tier:")
print(df.groupby("tier")["monthly_rx"].mean().round(1).to_string())
print("\nTop Territories by Tier A HCP Count:")
print(df[df["tier"] == "Tier A"].groupby("territory").size()
        .sort_values(ascending=False).head(5).to_string())

# ── Visualisations ─────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("HCP Segmentation Analysis — DrugX Launch", fontsize=13, fontweight="bold")

# Pie chart of tier distribution
tier_counts = df["tier"].value_counts()
axes[0].pie(tier_counts, labels=tier_counts.index,
            autopct="%1.1f%%", colors=["#e74c3c", "#f39c12", "#3498db"],
            startangle=90)
axes[0].set_title("HCP Tier Distribution")

# Avg Rx by Tier
avg_rx = df.groupby("tier")["monthly_rx"].mean()
axes[1].bar(avg_rx.index, avg_rx.values,
            color=["#e74c3c", "#f39c12", "#3498db"])
axes[1].set_title("Avg Monthly Rx by Tier")
axes[1].set_ylabel("Avg Monthly Rx Volume")

# Tier A by specialty
tier_a = df[df["tier"] == "Tier A"]
spec_counts = tier_a["specialty"].value_counts()
axes[2].barh(spec_counts.index, spec_counts.values, color="#e74c3c")
axes[2].set_title("Tier A HCPs by Specialty")
axes[2].set_xlabel("Count")

plt.tight_layout()
plt.savefig("reports/hcp_segmentation.png", dpi=150, bbox_inches="tight")
print("\n✅ Chart saved to reports/hcp_segmentation.png")

# Export segmented HCP list
df.to_csv("data/hcp_segmented.csv", index=False)
print("✅ Segmented HCP data saved to data/hcp_segmented.csv")
plt.show()
