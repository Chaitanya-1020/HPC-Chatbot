# import pandas as pd

# df = pd.read_csv("Data/cleaned/top500_cleaned_final.csv")

# print(df.columns.tolist())

# print(df[[
#     "list_year",
#     "list_month",
#     "system_name",
#     "country",
#     "rmax_tflops"
# ]].sort_values(
#     ["list_year", "list_month", "rmax_tflops"],
#     ascending=[False, False, False]
# ).head(10))
import pandas as pd

df = pd.read_csv("Data/cleaned/top500_cleaned_final.csv")

print(df["system_name"].str.contains("Frontier", case=False, na=False).sum())
print(df["system_name"].str.contains("El Capitan", case=False, na=False).sum())
print(df["system_name"].str.contains("Aurora", case=False, na=False).sum())