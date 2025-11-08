import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Paths
data_path = Path("data/IBM_HR_Employee_Attrition.csv")
output_dir = Path("outputs")
plots_dir = Path("plots")
output_dir.mkdir(exist_ok=True)
plots_dir.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(data_path)

# Summary statistics
summary_stats = df.describe(include='all')
summary_stats.to_csv(output_dir / "attrition_summary_stats.csv")

# Attrition rate
attr_rate = df["Attrition"].value_counts(normalize=True) * 100
plt.figure(figsize=(6,4))
sns.barplot(x=attr_rate.index, y=attr_rate.values, palette="coolwarm")
plt.title("Attrition Rate Distribution (%)")
plt.xlabel("Attrition")
plt.ylabel("Percentage")
plt.savefig(plots_dir / "attrition_rate_bar.png", bbox_inches="tight")
plt.close()

# Age distribution
plt.figure(figsize=(6,4))
sns.histplot(df["Age"], kde=True, color="teal", bins=20)
plt.title("Age Distribution of Employees")
plt.xlabel("Age")
plt.ylabel("Count")
plt.savefig(plots_dir / "age_distribution.png", bbox_inches="tight")
plt.close()

# KDE by Age
plt.figure(figsize=(6,4))
sns.kdeplot(data=df, x="Age", hue="Attrition", fill=True, common_norm=False)
plt.title("Attrition by Age Density")
plt.xlabel("Age")
plt.ylabel("Density")
plt.savefig(plots_dir / "attrition_kde_by_age.png", bbox_inches="tight")
plt.close()

# Attrition by Department
plt.figure(figsize=(8,5))
sns.countplot(data=df, x="Department", hue="Attrition", palette="Set2")
plt.title("Attrition Count by Department")
plt.xticks(rotation=20)
plt.savefig(plots_dir / "attrition_by_department.png", bbox_inches="tight")
plt.close()

# Attrition by Job Role
plt.figure(figsize=(10,6))
sns.countplot(data=df, y="JobRole", hue="Attrition", palette="Set1")
plt.title("Attrition by Job Role")
plt.savefig(plots_dir / "attrition_by_jobrole.png", bbox_inches="tight")
plt.close()

# Grouped summary
group_summary = (
    df.groupby(["Department", "Attrition"])
      .agg({"Age": "mean", "MonthlyIncome": "mean", "JobSatisfaction": "mean"})
      .reset_index()
)
group_summary.to_csv(output_dir / "attrition_group_summary.csv", index=False)

print("✅ All output files and plots have been generated successfully!")
