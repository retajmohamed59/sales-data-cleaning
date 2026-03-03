import pandas as pd
import os
import matplotlib.pyplot as plt

# -----------------------------
# Step 1: Load data
# -----------------------------
input_path = "data/index_1.csv"
df = pd.read_csv(input_path)

print("Original shape:", df.shape)

# -----------------------------
# Step 2: Basic cleaning
# -----------------------------

# Remove duplicates
df = df.drop_duplicates()

# Remove rows with missing values
df = df.dropna()

# -----------------------------
# Step 3: Standardize text columns
# -----------------------------
for col in df.select_dtypes(include=["object","string"]).columns:
    df[col] = df[col].str.strip()

# -----------------------------
# Step 4: Try converting date columns
# (هيشتغل لو عندك عمود تاريخ)
# -----------------------------
# -----------------------------
# Step 4: Safe date conversion
# -----------------------------
for col in df.columns:
    if "date" in col.lower():
        try:
            df[col] = pd.to_datetime(df[col], errors="coerce")
        except Exception:
            print(f"Could not convert column: {col}")
# -----------------------------
# Step 5: Simple analysis
# -----------------------------
numeric_cols = df.select_dtypes(include="number").columns

if len(numeric_cols) > 0:
    total_sales = df[numeric_cols[0]].sum()
    print("Total of first numeric column:", total_sales)

# -----------------------------
# Step 6: Save cleaned data
# -----------------------------
os.makedirs("data", exist_ok=True)
output_path = "data/cleaned_sales_data.csv"
df.to_csv(output_path, index=False)

print("✅ Data cleaned and saved successfully!")

# -----------------------------
# Step 7: Simple visualization (اختياري قوي)
# -----------------------------
if len(numeric_cols) > 0:
    df[numeric_cols[0]].head(10).plot(kind="bar")
    plt.title("Sample Numeric Column Visualization")
    plt.tight_layout()
    plt.savefig("data/sample_plot.png")