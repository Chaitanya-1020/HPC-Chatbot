"""
Controller

Reads every cleaned dataset
Calls the correct builder
Saves JSONL documents
"""

from pathlib import Path
import json
import pandas as pd

from builders.top500_builder import build_top500_document
from preprocessing.registry import REGISTRY

# (Later)
# from builders.green500_builder import build_green500_document
# from builders.country_builder import build_country_document
# from builders.statistics_builder import build_statistics_document
# from builders.historical_builder import build_historical_document


# -------------------------------------------------------

CLEAN_DATA = Path("Data/cleaned")

DOCUMENTS = Path("Data/documents")

DOCUMENTS.mkdir(exist_ok=True)

# -------------------------------------------------------

encodings = [

    "utf-8",

    "utf-8-sig",

    "utf-16",

    "cp1252",

    "latin1",

    "ISO-8859-1"

]

# -------------------------------------------------------

for file in CLEAN_DATA.glob("*.csv"):

    print("="*80)

    print(file.name)

    # -----------------------------

    df = None

    for enc in encodings:

        try:

            df = pd.read_csv(file, encoding=enc)

            print(f"Loaded using {enc}")

            break

        except:

            pass

    if df is None:

        continue

    # -----------------------------

    output = DOCUMENTS / f"{file.stem}.jsonl"

    with open(output,"w",encoding="utf-8") as writer:

        # -------------------------

        for index,row in df.iterrows():

            # ---------------------
            # Choose Builder
            # ---------------------

            builder = REGISTRY.get(file.stem)

            if builder is None:
                # no builder registered for this file
                continue

            doc = builder(row)

            # ---------------------

            writer.write(
                json.dumps({
                    "page_content": doc.page_content,
                    "metadata": doc.metadata
                }, ensure_ascii=False)
            )

            writer.write("\n")

    print(f"Saved : {output}")

print("\nDone.")