from pathlib import Path
import pandas as pd


def main():
    project_root = Path(__file__).resolve().parent.parent
    # establish paths to raw datasets
    raw_dir = project_root / "data/raw"
    uci_raw_path = raw_dir / "uci_diabetes"/ "diabetic_data.csv"
    sparcs_raw_path = raw_dir / "sparcs" / "hospital_inpatient_discharges_2024.csv"

    # establish paths for processed datasets
    processed_dir = project_root / "data/processed"
    uci_processed_path = processed_dir / "uci_diabetes_cleaned.csv"
    sparcs_processed_path = processed_dir / "sparcs_cleaned.csv"

    print(f"UCI file exists: {uci_raw_path.is_file()}")
    print(f"SPARCS file exists: {sparcs_raw_path.is_file()}")

    print("raw paths configured")
    print(f" - UCI: {uci_raw_path}")
    print(f" - Sparcs: {sparcs_raw_path}")

    print("\nProcessed paths configured")
    print(f" - UCI: {uci_processed_path}")
    print(f" - Sparcs: {sparcs_processed_path}")

if __name__ == "__main__":
    main()