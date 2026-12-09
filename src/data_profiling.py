import pandas as pd
# file path for CSV
file_path = "data/raw/uci_diabetes/diabetic_data.csv"
# load CSV
df = pd.read_csv(file_path)
# display first 5 rows
print(df.head())
# display number of rows and columns
print(df.shape)
# display all column names
print(df.columns)
# display data types
print(df.dtypes)
# display dataset summary
df.info()

# data profiling code block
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
# load CSV into raw_df and disable automatic missing value recigintion
raw_df = pd.read_csv(file_path, keep_default_na=False)

# display unique values and frequency count for max_glu. and A1Cresults
cols_to_check = ["max_glu_serum", "A1Cresult"]

for col in cols_to_check:
    print(f"\n==================={col}===================")

    print("--- raw_df (keep_default_na=False)---")
    print(raw_df[col].value_counts(dropna=False))
    print("\n--- Original df (default settings) ---")
    print("unique values:", raw_df[col].unique())
    print(df[col].value_counts(dropna=False))

