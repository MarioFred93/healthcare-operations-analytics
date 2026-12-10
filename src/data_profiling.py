import pandas as pd

# CHANGED load_data accepts file path and an optional boolean value.
#if no boolean value supplied, it defaults to true.
def load_data(file_path, keep_default_na=True, nrows=None):
    df = pd.read_csv(file_path, keep_default_na=keep_default_na, nrows=nrows)
    return df

def inspect_structure(df) :

    # display first 5 rows
    print(df.head())
    # display number of rows and columns
    print(df.shape)
    # display all column names
    print(df.columns)
    # display data types
    print(df.dtypes)
    # display dataset summary UPDATE for memory consumption
    df.info(memory_usage='deep')

# data profiling code block
def assess_missing_values(df) :
    # count number of recognized null values per column
    null_count = df.isnull().sum()
    print("\nRecognized Null Values")
    print(null_count)

    # calculate percentages of null values per column
    null_percentage = (null_count / df.shape[0] * 100).round(2)
    print("\nRecognized Null Values Percentage")
    print(null_percentage)

    # count occurrences of '?' per column
    question_mark_count = df.eq('?').sum()
    print("\nRecognized Question Mark Values")
    print(question_mark_count)

    # sort the missing values from highest to lowest
    # sorting both standard nulls and '?' counts so we have both available
    sorted_nulls = null_percentage.sort_values(ascending=False)
    print("\nSorted Null Values (Highest to Lowest):")
    print(sorted_nulls)

    sorted_question_marks = question_mark_count.sort_values(ascending=False)
    print("\nSorted Question Mark Values (Highest to Lowest):")
    print(sorted_question_marks)

# Data ingestion investigation
def investigate_ingestion(df, file_path, cols_to_check) :
    # load CSV into raw_df and disable automatic missing value Recognition
    raw_df = load_data(file_path, keep_default_na=False)
    for col in cols_to_check:
        print(f"\n==================={col}===================")

        print("--- raw_df (keep_default_na=False)---")
        print(raw_df[col].value_counts(dropna=False))
        print("\n--- Original df (default settings) ---")
        print("unique values:", df[col].unique())
        print(df[col].value_counts(dropna=False))

# Duplicate and primary key validation
def validate_identifiers(df) :

    # 1. total duplicate rows (beyond the occurrence)
    total_duplicate_rows = df.duplicated().sum()
    print("\nTotal duplicate rows:", total_duplicate_rows)

    # 2. duplicate encounter_id values
    duplicate_encounters = df['encounter_id'].duplicated().sum()
    print("\nTotal duplicate encounters:", duplicate_encounters)

    # 3. missing values in both identifiers
    missing_encounter_id = df['encounter_id'].isnull().sum()
    missing_patient_nbr = df['patient_nbr'].isnull().sum()
    print("\nTotal missing encounter_IDs:", missing_encounter_id)
    print("\nTotal missing patient_nbr:", missing_patient_nbr)
    # 4. total unique encounter ids
    unique_encounters = df['encounter_id'].nunique()
    print("\nTotal unique encounters:", unique_encounters)

    # 5. total number of unique patient_ids
    unique_patient_nbr = df['patient_nbr'].nunique()
    print("\nTotal unique patient nbr:", unique_patient_nbr)

    # 6. count of patient with multiple encounters
    multi_encounter_patients = (df['patient_nbr'].value_counts() > 1).sum()
    print("\nPatients with multiple encounters:", multi_encounter_patients)

    # 7. count of encounters beyond first per patient
    additional_encounters = unique_encounters - unique_patient_nbr
    print("\nEncounters beyond the first visit:", additional_encounters)

# Categorical profiling logic
def assess_categorical_values(df, categorical_columns) :
    for col in categorical_columns :
        print(f"\n================={col}==================")

        # unique_values
        unique_vals = df[col].unique()
        print("\nUnique values:", unique_vals)

        # number of distinct values (including missing values)
        num_distinct = df[col].nunique(dropna=False)
        print("Number of distinct values:", num_distinct)

        # Frequency count
        freq_counts = df[col].value_counts(dropna=False)
        print("\nFrequent values:")
        print(freq_counts)

        # Percentage distribution
        percent_distribution = (df[col].value_counts(normalize=True, dropna=False) * 100).round(2)
        print("\nPercent distribution (%):")
        print(percent_distribution)

# numerical profiling logic
def validate_numerical_ranges(df, numerical_columns) :
    for col in numerical_columns :
        print(f"\n================{col}==================")

        min_val = df[col].min()
        max_val = df[col].max()
        mean_val = round(df[col].mean(),2)
        median_val = round(df[col].median(),2)
        std_val = round(df[col].std(),2)
        missing_val = df[col].isnull().sum()
        negative_val = (df[col] < 0).sum()
        zero_count = (df[col] == 0).sum()

        print(f"Minimum value: {min_val}")
        print(f"Maximum value: {max_val}")
        print(f"Mean value: {mean_val}")
        print(f"Median value: {median_val}")
        print(f"Standard deviation: {std_val}")
        print(f"Missing value: {missing_val}")
        print(f"Negative value: {negative_val}")
        print(f"Zero-count: {zero_count}")


def main():
    # dataset 1
    uci_file_path = "data/raw/uci_diabetes/diabetic_data.csv"
    # dataset 2
    sparcs_file_path = "data/raw/sparcs/hospital_inpatient_discharges_2024.csv"

    # load data functions
    uci_df = load_data(uci_file_path)
    sparcs_df = load_data(sparcs_file_path)

    inspect_structure(uci_df)

    assess_missing_values(uci_df)

    cols_to_check = ["max_glu_serum", "A1Cresult"]

    investigate_ingestion(uci_df, uci_file_path, cols_to_check)

    validate_identifiers(uci_df)

    categorical_columns = [
        "race",
        "gender",
        "age",
        "readmitted",
        "change",
        "diabetesMed",
        "admission_type_id",
        "discharge_disposition_id",
        "admission_source_id"
    ]

    assess_categorical_values(uci_df, categorical_columns)

    numerical_columns = [
        "time_in_hospital",
        "num_lab_procedures",
        "num_procedures",
        "num_medications",
        "number_outpatient",
        "number_emergency",
        "number_inpatient",
        "number_diagnoses"
    ]
    validate_numerical_ranges(uci_df, numerical_columns)

    print("\n================ SPARCS DATASET ==============")
    inspect_structure(sparcs_df)
    assess_missing_values(sparcs_df)

    sparcs_categorical_columns = [
        "Health Service Area",
        "Age Group",
        "Gender",
        "Race",
        "Ethnicity",
        "Type of Admission",
        "Patient Disposition",
        "APR Severity of Illness Description",
        "Emergency Department Indicator",
        "Length of Stay"
    ]

    assess_categorical_values(sparcs_df, sparcs_categorical_columns)

    sparcs_numerical_columns = [
        "Total Charges",
        "Total Costs"
    ]

    validate_numerical_ranges(sparcs_df, sparcs_numerical_columns)

    print(sparcs_df["Birth Weight"].dtype)

    print(sparcs_df["Birth Weight"].map(type).value_counts())

    print(sparcs_df["Birth Weight"].value_counts(dropna=False))

    birth_weight = sparcs_df["Birth Weight"]

    converted_weight = pd.to_numeric(
        birth_weight, errors="coerce"
    )

    invalid_values = birth_weight.notna() & converted_weight.isna()

    print("Invalid numerical values:", invalid_values.sum())
    print(birth_weight[invalid_values].value_counts())




if __name__ == "__main__":
    main()