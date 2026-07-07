from pathlib import Path
import pandas as pd


class StructuredSearch:

    def __init__(self):

        self.df = pd.read_csv(
            Path("Data/cleaned/top500_cleaned_final.csv")
        )

        # Numeric safety
        self.df["list_year"] = pd.to_numeric(
            self.df["list_year"],
            errors="coerce"
        )

        self.df["list_month"] = pd.to_numeric(
            self.df["list_month"],
            errors="coerce"
        )

        self.df["rmax_tflops"] = pd.to_numeric(
            self.df["rmax_tflops"],
            errors="coerce"
        )

        self.df["rpeak_tflops"] = pd.to_numeric(
            self.df["rpeak_tflops"],
            errors="coerce"
        )

    # --------------------------------------------------------
    # Fastest Supercomputer
    # --------------------------------------------------------

    def fastest_supercomputer(self):

        latest_year = self.df["list_year"].max()

        latest = self.df[
    (self.df["list_year"] == 2024) &
    (self.df["list_month"] == 11)
]

        latest_month = latest["list_month"].max()

        latest = latest[
            latest["list_month"] == latest_month
        ]

        latest = latest.sort_values(
    "rmax_tflops",
    ascending=False
)

        row = latest.iloc[0]

        return f"""
TOP500 Supercomputer

System Name : {row['system_name']}

Country : {row['country']}

Manufacturer : {row['manufacturer']}

Architecture : {row['architecture']}

Processor : {row['processor_family']}

Accelerator : {row['accelerator_family']}

Measured Performance : {row['rmax_tflops']} TFLOPS

Peak Performance : {row['rpeak_tflops']} TFLOPS

Power : {row['power_kw']} kW

Benchmark : {row['benchmark']}

TOP500 List : {int(row['list_month'])}/{int(row['list_year'])}
"""

    # --------------------------------------------------------
    # Search by Name
    # --------------------------------------------------------

    def search_system(self, system):

        return self.df[
            self.df["system_name"]
            .str.contains(
                system,
                case=False,
                na=False
            )
        ]

    # --------------------------------------------------------
    # Search by Country
    # --------------------------------------------------------

    def systems_by_country(self, country):

        return self.df[
            self.df["country"]
            .str.lower()
            == country.lower()
        ]