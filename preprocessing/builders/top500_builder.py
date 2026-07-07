"""
Build LangChain Documents for TOP500 dataset
"""

from langchain_core.documents import Document
import pandas as pd


# ----------------------------------------------------
# Helper Functions
# ----------------------------------------------------

def safe_value(value):
    """Return None for empty values."""

    if pd.isna(value):
        return None

    value = str(value).strip()

    if value in ["", "Unknown", "nan", "None"]:
        return None

    return value


# ----------------------------------------------------
# Build Narrative
# ----------------------------------------------------

def build_top500_document(row):

    system = safe_value(row.get("system_name"))
    site = safe_value(row.get("site_name"))
    country = safe_value(row.get("country"))
    manufacturer = safe_value(row.get("manufacturer"))
    architecture = safe_value(row.get("architecture"))

    processor_family = safe_value(row.get("processor_family"))
    processor_model = safe_value(row.get("processor_model"))

    accelerator_family = safe_value(row.get("accelerator_family"))
    accelerator_model = safe_value(row.get("accelerator_model"))

    total_nodes = safe_value(row.get("total_nodes"))
    total_cores = safe_value(row.get("total_cores"))

    memory = safe_value(row.get("total_memory_tb"))

    interconnect = safe_value(row.get("interconnect"))

    rmax = safe_value(row.get("rmax_tflops"))
    rpeak = safe_value(row.get("rpeak_tflops"))

    power = safe_value(row.get("power_kw"))

    benchmark = safe_value(row.get("benchmark"))

    install_year = safe_value(row.get("year_installed"))

    list_year = safe_value(row.get("list_year"))
    list_month = safe_value(row.get("list_month"))

    lines = []

    # -------------------------------
    # Title
    # -------------------------------

    lines.append(f"Supercomputer: {system}")
    lines.append("")

    # -------------------------------
    # Description
    # -------------------------------

    description = []

    if system:
        description.append(f"{system} is a high-performance supercomputer")

    if site and country:
        description.append(f"located at {site}, {country}")

    if manufacturer:
        description.append(f"manufactured by {manufacturer}")

    if architecture:
        description.append(f"based on the {architecture} architecture")

    if description:
        lines.append(" ".join(description) + ".")

    lines.append("")

    # -------------------------------
    # Hardware
    # -------------------------------

    lines.append("Hardware Specifications")

    if processor_family:
        lines.append(f"- Processor Family: {processor_family}")

    if processor_model:
        lines.append(f"- Processor Model: {processor_model}")

    if accelerator_family:
        lines.append(f"- Accelerator Family: {accelerator_family}")

    if accelerator_model:
        lines.append(f"- Accelerator Model: {accelerator_model}")

    if total_nodes:
        lines.append(f"- Compute Nodes: {total_nodes}")

    if total_cores:
        lines.append(f"- CPU Cores: {total_cores}")

    if memory:
        lines.append(f"- Total Memory: {memory} TB")

    if interconnect:
        lines.append(f"- Interconnect: {interconnect}")

    lines.append("")

    # -------------------------------
    # Performance
    # -------------------------------

    lines.append("Performance")

    if rmax:
        lines.append(f"- Measured Performance (Rmax): {rmax} TFLOPS")

    if rpeak:
        lines.append(f"- Peak Performance (Rpeak): {rpeak} TFLOPS")

    if power:
        lines.append(f"- Power Consumption: {power} kW")

    lines.append("")

    # -------------------------------
    # Benchmark
    # -------------------------------

    if benchmark:
        lines.append(f"Benchmark Used: {benchmark}")

    if install_year:
        lines.append(f"Installation Year: {install_year}")

    if list_month and list_year:
        lines.append(f"TOP500 List: {list_month}/{list_year}")

    page_content = "\n".join(lines)

    metadata = {

        "source": "top500",

        "system_name": system,

        "country": country,

        "manufacturer": manufacturer,

        "processor_family": processor_family,

        "accelerator_family": accelerator_family,

        "architecture": architecture,

        "benchmark": benchmark,

        "year": list_year,

        "month": list_month

    }

    return Document(

        page_content=page_content,

        metadata=metadata

    )