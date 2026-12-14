from pathlib import Path
import pandas as pd

def load_uci_data(file_path):
    df = pd.read_csv(
        file_path,
        keep_default_na=False,
        na_values=["?"],
        dtype={"payer_code": "string"}
    )
    return df


def load_sparcs_data(file_path):
    df = pd.read_csv(
        file_path,
        dtype={"Birth Weight": "string"},
        low_memory=False
    )
    return df

def standardize_column_names(df):
    df = df.copy(deep=False)
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)

    )
    return df

def assess_empty_strings(df):
    text_cols = df.select_dtypes(include=["object", "string"]).columns

    for col in text_cols:
        empty_count = df[col].str.strip().eq("").sum()
        print(f"{col}: {empty_count}")

def validate_missing_values(df):
    missing_count = df.isnull().sum()
    missing_pct = (df.isnull().mean() * 100).round(2)

    missing_summary = pd.DataFrame({
        "Missing count": missing_count,
        "Missing %": missing_pct
    })

    # Filter to only columns with at least one missing value and sort highest to lowest
    missing_summary = missing_summary[missing_summary["Missing count"] > 0]
    missing_summary = missing_summary.sort_values(by="Missing count", ascending=False)

    print(missing_summary)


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

    uci_df = load_uci_data(uci_raw_path)

    print("\n--- UCI Ingestion Validation ---")
    print(f"Rows: {uci_df.shape[0]}")
    print(f"Columns: {uci_df.shape[1]}")
    print(f"max_glu_serum literal 'None': {(uci_df['max_glu_serum'] == 'None').sum()}")
    print(f"A1Cresult literal 'None': {(uci_df['A1Cresult'] == 'None').sum()}")
    print(f"Missing race values: {uci_df['race'].isnull().sum()}")
    print(f"Missing weight values: {uci_df['weight'].isnull().sum()}")

    sparcs_df = load_sparcs_data(sparcs_raw_path)

    print("\n--- SPARCS Ingestion Validation ---")
    print(f"Rows: {sparcs_df.shape[0]}")
    print(f"Columns: {sparcs_df.shape[1]}")
    print(f"Birth Weight dtype: {sparcs_df['Birth Weight'].dtype}")
    print(f"Missing Birth Weight: {sparcs_df['Birth Weight'].isnull().sum()}")
    print(f"Unknown Birth Weight: {(sparcs_df['Birth Weight'] == 'UNKN').sum()}")

    uci_df = standardize_column_names(uci_df)
    sparcs_df = standardize_column_names(sparcs_df)

    print("\n--- Column Name Standardization Validation ---")
    print("UCI columns:", uci_df.columns.tolist())
    print("\nSPARCS columns:", sparcs_df.columns.tolist())

    print(f"\nUCI duplicate columns: {uci_df.columns.duplicated().sum()}")
    print(f"UCI dimensions: {uci_df.shape}")

    print(f"\nSPARCS duplicate columns: {sparcs_df.columns.duplicated().sum()}")
    print(f"SPARCS dimensions: {sparcs_df.shape}")

    print("\n--- UCI Empty String Assessment ---")
    assess_empty_strings(uci_df)

    print("\n--- SPARCS Empty String Assessment ---")
    assess_empty_strings(sparcs_df)

    print("\n--- UCI Missing Value Validation ---")
    validate_missing_values(uci_df)

    print("\n--- SPARCS Missing Value Validation ---")
    validate_missing_values(sparcs_df)


if __name__ == "__main__":
    main()