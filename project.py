# City Water Pipeline Leakage Analysis

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import zscore

np.random.seed(42)

days = np.arange(1, 31)
water_supplied = np.random.normal(500, 20, 30)       # MLD
water_consumed = water_supplied - np.random.normal(30, 5, 30)

data = pd.DataFrame({
    "Day": days,
    "Water_Supplied (MLD)": water_supplied,
    "Water_Consumed (MLD)": water_consumed
})

data["Water_Loss (MLD)"] = data["Water_Supplied (MLD)"] - data["Water_Consumed (MLD)"]


data["Z_Score"] = zscore(data["Water_Loss (MLD)"])

leakage_days = data[np.abs(data["Z_Score"]) > 2]

print("\nComplete Water Loss Data:\n")
print(data)

print("\nPotential Leakage Days (Z-Score > 2):\n")
print(leakage_days)


plt.figure(figsize=(10,5))
plt.plot(data["Day"], data["Water_Loss (MLD)"], marker='o', label="Water Loss")
plt.scatter(leakage_days["Day"], leakage_days["Water_Loss (MLD)"],
            color='red', s=100, label="Leakage Detected")

plt.title("City Water Pipeline Leakage Detection")
plt.xlabel("Day")
plt.ylabel("Water Loss (MLD)")
plt.legend()
plt.grid(True)
plt.show()

