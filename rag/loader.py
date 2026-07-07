from pathlib import Path
import pandas as pd

from builders.top500_builder import build_top500_document

CLEAN_DATA = Path("Data/cleaned")

encodings = [

    "utf-8",

    "utf-8-sig",

    "utf-16",

    "cp1252",

    "latin1"

]


def load_documents():

    documents = []

    for file in CLEAN_DATA.glob("*.csv"):

        print(f"Loading {file.name}")

        df = None

        for enc in encodings:

            try:

                df = pd.read_csv(file,encoding=enc)

                break

            except UnicodeDecodeError:
                continue

            except Exception as e:
                print(f"Error reading {file.name}: {e}")

        if df is None:

            continue

        if file.stem=="top500_cleaned_final":

            for _,row in df.iterrows():

                documents.append(

                    build_top500_document(row)

                )

    return documents