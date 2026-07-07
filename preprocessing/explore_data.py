# from pathlib import Path
# import pandas as pd
# RAW_DATA = Path("Data/raw")
# csv_files = list(RAW_DATA.glob("*.csv"))
# print(csv_files)
# for file in csv_files:

#     df = pd.read_csv(file, encoding="cp1252")

#     print(file.name)
# from pathlib import Path
# import pandas as pd

# RAW_DATA = Path("Data/raw")

# for file in RAW_DATA.glob("*.csv"):
#     print(file.resolve())

#     df = pd.read_csv(file, encoding="cp1252")

#     print(file.name)
from pathlib import Path
import pandas as pd

RAW_DATA = Path("Data/raw")

encodings = [
    "utf-8",
    "utf-8-sig",
    "utf-16",
    "cp1252",
    "latin1",
    "ISO-8859-1"
]

for file in RAW_DATA.glob("*.csv"):

    print("\n" + "="*80)

    print(f"Reading: {file.name}")

    for enc in encodings:
        try:
            df = pd.read_csv(file, encoding=enc)

            print(f"Encoding : {enc}")
            print(f"Shape    : {df.shape}")

            print("\nColumns")

            print(df.columns.tolist())

            print("\nFirst 5 Rows")

            print(df.head())

            break

        except Exception:
            pass