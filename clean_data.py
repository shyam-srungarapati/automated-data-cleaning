import pandas as pd
import os 
input_file = "data/customers_dirty.csv"
output_file = "output/customers_cleaned.csv"
os.makedirs("output", exist_ok=True)
df = pd.read_csv(input_file)

print("Original Data:")
print(df)

df = df.drop_duplicates()
df.columns = df.columns.str.strip()


df["Name"] = df["Name"].astype("string").str.strip().str.title()
df["City"] = df["City"].astype("string").str.strip().str.title()

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

df["Email"] = df["Email"].astype("string").str.strip().str.lower()

df["Email"] = df["Email"].replace(
    ["", "not available", "nan"], pd.NA
)

df.loc[
    ~df["Email"].str.match(
        r"^[\w.+-]+@[\w-]+\.[\w.-]+$",
        na=False
    ),
    "Email"
] = pd.NA

df["JoinDate"] = pd.to_datetime(
    df["JoinDate"],
    format="%Y-%m-%d",
    errors="coerce"
)

missing_dates = df["JoinDate"].isna()

df.loc[missing_dates, "JoinDate"] = pd.to_datetime(
    df.loc[missing_dates, "JoinDate"],
    format="%d/%m/%Y",
    errors="coerce"
)

df.to_csv(output_file, index=False)

print("\nCleaned Data:")
print(df)

print("\nData cleaning completed successfully!")
print("Cleaned file saved at:", output_file)