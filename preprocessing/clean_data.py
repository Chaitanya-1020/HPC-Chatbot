from pathlib import Path
import pandas as pd

RAW_DATA = Path("Data/raw")
CLEAN_DATA = Path("Data/cleaned")

CLEAN_DATA.mkdir(exist_ok=True)

encodings = [
    "utf-8",
    "utf-8-sig",
    "utf-16",
    "cp1252",
    "latin1",
    "ISO-8859-1"
]

for file in RAW_DATA.glob("*.csv"):

    print("=" * 80)
    print(file.name)

    df = None

    for enc in encodings:
        try:
            df = pd.read_csv(file, encoding=enc)
            print(f"Loaded with {enc}")
            break
        except:
            pass

    if df is None:
        print("Cannot read file")
        continue

    # Remove duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)

    print(f"Duplicates Removed : {before-after}")

    # Remove extra spaces in column names
    df.columns = df.columns.str.strip()

    # Remove extra spaces in text columns
    for col in df.select_dtypes(include="object"):

        df[col] = df[col].astype(str).str.strip()

    # Replace missing text values
    text_cols = df.select_dtypes(include="object").columns

    df[text_cols] = df[text_cols].replace("nan", "Unknown")

    df[text_cols] = df[text_cols].fillna("Unknown")

    # Replace missing numeric values

    num_cols = df.select_dtypes(include="number").columns

    df[num_cols] = df[num_cols].fillna(0)

    output = CLEAN_DATA / file.name

    df.to_csv(output, index=False)

    print("Saved :", output)