# Development Journal
## Project 1 — Healthcare Operations and Patient Analytics

**Author:** Mario Frederick  
**Project started:** December 2026  
**Current phase:** Data profiling and preparation  
**Current branch:** feature/data-preparation

---

## Entry 001 — Business Understanding and Requirements

### Objective
Establish the business problem, identify stakeholders, define analytical objectives and understand how the findings could support organizational decisions.

### Work Completed
- Identified three primary stakeholders:
  - Chief Operating Officer
  - Director of Patient Services
  - Director of Quality Improvement
- Established hospital utilization and 30-day readmissions as primary areas of investigation.
- Identified potential relationships between patient characteristics, previous hospital visits, medication changes and readmissions.
- Defined preliminary KPIs and business requirements.

### Business Understanding
Longer hospital stays increase resource utilization and can affect hospital capacity. Frequent readmissions may indicate opportunities to investigate discharge planning, outpatient follow-up and resource allocation.

### Lessons Learned
- Business requirements should guide technical development.
- KPIs must be measurable using available data.
- Correlation does not establish causation.
- Analytical findings should support business decisions without making unsupported clinical conclusions.

---

## Entry 002 — Development Environment and Version Control

### Objective
Establish an organized, reproducible development environment.

### Work Completed
- Configured Python 3.12.16 on an Apple Silicon MacBook.
- Created an isolated Python virtual environment.
- Installed PostgreSQL 17.12.
- Configured DBeaver and verified database connectivity.
- Installed Tableau Public.
- Verified Microsoft Excel functionality.
- Installed Python libraries required for data analysis, visualization, database connectivity and testing.
- Generated requirements.txt.
- Created the GitHub repository.
- Configured .gitignore to exclude raw datasets, virtual environments, credentials and temporary files.
- Created the project directory structure.
- Developed the initial README.

### Technical Decisions
Python will be used for data preparation and statistical analysis, PostgreSQL for data storage and SQL analysis, Excel for independent KPI verification, and Tableau for visualization.

Git feature branches will separate development work from the stable main branch.

### Challenges and Resolutions
- PostgreSQL commands were initially unavailable through the terminal. Updated the shell PATH configuration.
- Corrected an incorrectly configured Git username setting.
- Verified that the project uses its virtual environment rather than the system Python installation.

### Testing Results
- PostgreSQL connection successful.
- Python virtual environment verified.
- Package dependency check returned no broken requirements.
- GitHub repository initialized successfully.

### Lessons Learned
- Virtual environments isolate project dependencies.
- Version control supports traceability and collaboration.
- Raw datasets and credentials should not be committed to public repositories.

---

## Entry 003 — Data Discovery and Acquisition

### Objective
Identify reliable healthcare datasets that support the project's business requirements.

### Datasets Evaluated

| Dataset | Decision |
|---|---|
| UCI Diabetes 130-US Hospitals | Selected as primary dataset |
| NYS SPARCS 2024 | Selected as secondary dataset |
| HCUP Nationwide Readmissions Database | Deferred |

### Dataset Selection

The UCI dataset supports historical encounter-level analysis of readmissions, patient characteristics, medication changes and previous hospital utilization.

The SPARCS dataset supports hospital utilization, estimated costs, charges, diagnoses and discharge analysis.

### Data Inventory

| Dataset | Records | Columns |
|---|---:|---:|
| UCI Diabetes | 101,766 | 50 |
| SPARCS 2024 | 2,196,737* | 33* |
| Combined | 2,298,503* | Separate schemas |

*SPARCS dimensions are based on the source portal and remain subject to local validation.

### Technical Decisions
- Maintain separate data preparation pipelines for each dataset.
- Store raw datasets separately.
- Preserve original source data.
- Avoid joining unrelated patient records.
- Use PostgreSQL and Python to process the larger dataset.
- Export aggregated results for Excel and Tableau.

### Limitations
- UCI does not provide hospital costs or exact readmission dates.
- UCI previous visit counts represent the preceding year rather than 30 days.
- SPARCS does not provide patient identifiers suitable for tracking readmissions.
- The datasets represent different populations and historical periods.
- Hospital charges and estimated costs are different financial measures.

### Lessons Learned
Dataset selection requires evaluating business relevance, data availability, granularity, limitations and processing requirements.

---

## Entry 004 — Initial Data Profiling

**Assignment:** 2.1  
**File:** src/data_profiling.py  
**Status:** Complete

### Objective
Understand the structure of the primary dataset before performing transformations.

### Implementation
Used Pandas to load the CSV and inspect:

- First five records using head().
- Dataset dimensions using shape.
- Column names using columns.
- Data types using dtypes.
- Dataset summary using info().

### Verified Results

| Metric | Result |
|---|---:|
| Total encounters | 101,766 |
| Total columns | 50 |
| Integer columns | 13 |
| String columns | 37 |
| Reported DataFrame memory usage | 38.8 MB |

### Lessons Learned
Data profiling establishes an initial understanding of dataset structure and potential quality issues before cleaning begins.

Understanding data types is important because incorrect interpretations can affect calculations, filtering, database design and analytical results.

---

## Entry 005 — Missing Data Assessment

**Assignment:** 2.2  
**Status:** Complete

### Objective
Identify missing values, quantify their frequency and investigate alternative representations of missing information.

### Implementation
- Used isnull() and sum() to count recognized null values.
- Calculated missing-value percentages.
- Rounded percentages to two decimal places.
- Used eq('?') to identify question-mark placeholders.
- Sorted results in descending order.

### Initial Findings

| Column | Count | Percentage | Representation |
|---|---:|---:|---|
| weight | 98,569 | 96.86% | ? |
| max_glu_serum | 96,420 | 94.75% | NaN |
| A1Cresult | 84,748 | 83.28% | NaN |
| medical_specialty | 49,949 | 49.08% | ? |
| payer_code | 40,256 | 39.56% | ? |
| race | 2,273 | 2.23% | ? |
| diag_3 | 1,423 | 1.40% | ? |
| diag_2 | 358 | 0.35% | ? |
| diag_1 | 21 | 0.02% | ? |

### Challenges and Resolutions
Initially used isnull() when attempting to identify question-mark placeholders. Corrected the implementation by using eq('?').

Improved efficiency by reusing the previously calculated null counts rather than repeating the same operation.

### Business Implications
Removing records without investigating missing information could introduce bias, reduce the available sample and affect KPI calculations.

### Lessons Learned
- Missing information can have multiple representations.
- Pandas does not automatically recognize every missing-value placeholder.
- High missing-value percentages do not automatically justify removing a column.
- Data quality decisions must consider business relevance and source definitions.

---

## Entry 006 — Data Ingestion Investigation

**Assignment:** 2.2.1  
**Date:** December 8–9, 2026  
**Status:** Complete

### Objective
Investigate whether Pandas' default CSV ingestion behavior incorrectly interprets meaningful laboratory categories as missing values.

### Hypothesis
Pandas automatically converts the literal string 'None' into a null value when loading the dataset.

### Implementation
- Created a second DataFrame named raw_df.
- Disabled default missing-value recognition using keep_default_na=False.
- Created a reusable file path variable.
- Used a loop to investigate max_glu_serum and A1Cresult.
- Compared category frequencies between the original and raw DataFrames.
- Preserved both DataFrames without modifying the source dataset.

### Verified Findings

| Column | Original category | Count |
|---|---|---:|
| max_glu_serum | None | 96,420 |
| max_glu_serum | Norm | 2,597 |
| max_glu_serum | >200 | 1,485 |
| max_glu_serum | >300 | 1,264 |
| A1Cresult | None | 84,748 |
| A1Cresult | >8 | 8,216 |
| A1Cresult | Norm | 4,990 |
| A1Cresult | >7 | 3,812 |

The investigation confirmed that Pandas converted the literal 'None' category into NaN while preserving the frequencies of the remaining categories.

### Challenges and Resolutions

| Issue | Resolution |
|---|---|
| Incorrect file path | Restored the correct source path |
| Misspelled column names | Corrected column references |
| Unused import | Removed unnecessary dependency |
| Duplicate variable assignment | Simplified assignment |
| Incorrect newline formatting | Corrected escape sequence |
| Incorrect DataFrame reference | Corrected comparison logic |

### Technical Decision
Preserve the original laboratory categories during ingestion until their definitions have been confirmed using source documentation.

Implement explicit missing-value handling during the data cleaning phase rather than relying entirely on Pandas defaults.

### Business Implications
Incorrectly classifying laboratory categories as missing information could result in misleading data quality reports, unnecessary record exclusions and biased analytical findings.

### Industry Best Practices
- Validate source data before transformation.
- Investigate unexpected missing-value patterns.
- Preserve raw data.
- Compare results before and after ingestion changes.
- Document assumptions and transformation decisions.
- Avoid destructive changes during preliminary profiling.

### Testing Results
- Script executed successfully.
- Laboratory category counts verified.
- Total encounter count remained unchanged.
- Git commit and remote push completed successfully.
- Working tree confirmed clean.

### Version Control
**Branch:** feature/data-preparation

**Commit:** 17daf7b

**Commit message:** Implement initial data profiling and missing value investigation

### Interview Talking Point
During a healthcare analytics project, I identified an unusually high percentage of missing laboratory values. Instead of immediately removing those records, I investigated how Pandas was interpreting the source data.

I loaded a second DataFrame with automatic missing-value recognition disabled and compared the category frequencies. This confirmed that the ingestion process was converting an existing category into null values.

The investigation helped me establish a more reliable approach to missing-value handling before developing the cleaning pipeline.

### Future Improvements
- Refactor profiling operations into reusable functions.
- Generate structured data quality reports.
- Implement automated validation tests.
- Confirm laboratory category definitions.
- Improve consistency of output formatting.

---
**Next assignment:** 2.3 — Duplicate and Primary Key Validation

## Entry 007 — Duplicate and Primary Key Validation

### Objective

Validate the integrity of encounter and patient identifiers and determine the relationship between patients and hospital encounters.

### Implementation

- Used `.duplicated().sum()` to identify duplicate records and encounter identifiers.
- Used `.isnull().sum()` to identify missing identifiers.
- Used `.nunique()` to calculate unique encounters and patients.
- Used `.value_counts()` with Boolean filtering to identify patients with multiple encounters.
- Calculated the number of encounters beyond the first recorded encounter per patient.

### Results

| Validation | Result |
|---|---:|
| Total encounters | 101,766 |
| Duplicate rows | 0 |
| Duplicate encounter IDs | 0 |
| Missing encounter IDs | 0 |
| Missing patient identifiers | 0 |
| Unique patients | 71,518 |
| Patients with multiple encounters | 16,773 |
| Additional encounters | 30,248 |

### Technical Decisions

The `encounter_id` field is suitable as the primary key for the encounters table because it uniquely identifies each encounter.

The `patient_nbr` field cannot serve as the primary key for the encounters table because patients may have multiple hospital encounters. Instead, it can serve as a foreign key referencing a separate patients table.

### Business Significance

Approximately 23.45% of unique patients have multiple recorded encounters. This population provides an opportunity to investigate recurring healthcare utilization and potential associations with early readmission.

Additional encounters should not automatically be classified as readmissions because the dataset does not provide exact encounter dates.

### Lessons Learned

- Understanding dataset granularity is essential before designing a database.
- Primary keys must uniquely identify records.
- Repeat encounters and early readmissions are different metrics.
- Identifier integrity does not guarantee overall data quality.

### Version Control

- Branch: `feature/data-preparation`
- Commit: `1b9579c`
- Message: `Add duplicate and primary key validation`
- Status: Completed and pushed to GitHub.

---

## Entry 008 — Data Profiling Refactoring and Modularization

### Objective

Improve the maintainability, readability, and reusability of the data profiling script before introducing the second healthcare dataset.

### Problem Identified

As additional profiling requirements were implemented, the script was becoming increasingly monolithic. Keeping all operations within a single execution block would make future development, testing, and maintenance more difficult.

### Implementation

Refactored the existing profiling operations into independent functions:

| Function | Responsibility |
|---|---|
| `load_data()` | Load CSV datasets |
| `inspect_structure()` | Examine dataset dimensions, columns, and data types |
| `assess_missing_values()` | Identify missing values and missing-value placeholders |
| `investigate_ingestion()` | Investigate Pandas missing-value interpretation |
| `validate_identifiers()` | Validate UCI encounter and patient identifiers |
| `main()` | Coordinate program execution |

Implemented the Python entry-point convention:

```python
if __name__ == "__main__":
    main()
```

### Technical Decisions

- Applied the single-responsibility principle.
- Used function parameters instead of unnecessary hardcoded values.
- Centralized CSV ingestion.
- Separated execution logic from profiling operations.
- Retained dataset-specific identifier validation separately from general profiling functions.

### Challenges and Solutions

During refactoring, I encountered challenges with function scope, indentation, parameter passing, default arguments, and the placement of the program entry point.

These issues were resolved by separating function definitions from function calls and using `main()` to control execution.

### Testing and Validation

Executed the refactored script and compared the results against the original implementation.

Verified that the following remained unchanged:

- Dataset dimensions.
- Missing-value counts.
- Missing-value percentages.
- Ingestion investigation results.
- Duplicate counts.
- Unique patient and encounter counts.

No changes to the underlying dataset were made.

### Lessons Learned

- Refactoring improves code structure without intentionally changing functionality.
- Functions improve maintainability and reduce code duplication.
- Parameterization allows functions to support multiple datasets.
- Regression validation helps identify unintended changes after refactoring.
- Automated regression testing remains a future improvement.

### Version Control

- Branch: `feature/data-preparation`
- Commit: `2ef0992`
- Message: `Refactor data profiling into reusable functions`
- Status: Completed and pushed to GitHub.

---

## Entry 009 — Categorical Data Profiling

### Objective

Investigate categorical distributions, identify unexpected values, and establish preliminary business metrics.

### Implementation

Developed the reusable `assess_categorical_values()` function.

The function accepts a DataFrame and a list of categorical columns and calculates:

- Unique values.
- Number of distinct categories.
- Category frequency counts.
- Percentage distributions.
- Missing-value categories.

Used the following Pandas methods:

- `.unique()`
- `.nunique(dropna=False)`
- `.value_counts(dropna=False)`
- `.value_counts(normalize=True, dropna=False)`

### Results

| Column | Distinct Categories |
|---|---:|
| Race | 6 |
| Gender | 3 |
| Age | 10 |
| Readmitted | 3 |
| Medication change | 2 |
| Diabetes medication | 2 |
| Admission type | 8 |
| Discharge disposition | 26 |
| Admission source | 17 |

### Preliminary Readmission Distribution

| Readmission Status | Encounters | Percentage |
|---|---:|---:|
| No recorded readmission | 54,864 | 53.91% |
| Readmission after 30 days | 35,545 | 34.93% |
| Readmission under 30 days | 11,357 | 11.16% |
| Total | 101,766 | 100.00% |

### Additional Findings

- 47,011 encounters involved a recorded medication change.
- 78,363 encounters involved diabetes medication.
- 2,273 encounters contained an unknown race represented by `?`.
- Three encounters contained an `Unknown/Invalid` gender value.
- Admission and discharge identifiers require interpretation using the supplied mapping file.

### Challenges and Solutions

Initially, I incorrectly divided normalized category frequencies by the number of distinct categories.

I learned that `normalize=True` already divides category frequencies by the total number of included observations. Multiplying the normalized result by 100 produces the percentage distribution.

I also corrected the distinct-category calculation to include missing values.

### Business Significance

The preliminary early readmission rate is 11.16% across all recorded encounters.

This provides an initial baseline for future analysis involving patient demographics, medication changes, discharge disposition, and previous healthcare utilization.

The final readmission KPI may differ after eligibility rules and discharge-related exclusions are established.

### Lessons Learned

- Categorical profiling identifies data quality issues and business-relevant distributions.
- Numerical identifiers may represent categorical information.
- Percentage calculations require an appropriate denominator.
- Rounded percentages can conceal small populations, making frequency counts important.
- Unknown categories should be investigated rather than automatically removed.

### Version Control

- Branch: `feature/data-preparation`
- Commit: `30df406`
- Message: `Add categorical and numerical data profiling`
- Status: Completed and pushed to GitHub.

---

## Entry 010 — Numerical Data Profiling

### Objective

Assess numerical distributions, identify potentially invalid values, and establish preliminary hospital utilization metrics.

### Implementation

Developed the reusable `validate_numerical_ranges()` function.

The function calculates:

- Minimum.
- Maximum.
- Mean.
- Median.
- Standard deviation.
- Missing-value count.
- Negative-value count.
- Zero-value count.

### Results

| Numerical Field | Min | Max | Mean | Median | Std. Dev. |
|---|---:|---:|---:|---:|---:|
| Length

## Current Project Status

- [x] Business understanding
- [x] Preliminary business requirements
- [x] Development environment
- [x] Repository initialization
- [x] Dataset selection
- [x] Dataset acquisition
- [x] Git branch configuration
- [x] Initial UCI data profiling
- [x] Missing data assessment
- [x] Data ingestion investigation
- [x] Duplicate and primary key validation
- [x] Code refactoring and modularization
- [x] Categorical value assessment
- [x] Numerical range validation
- [ ] SPARCS data profiling
- [ ] Data quality report
- [ ] Data dictionary
- [ ] Data cleaning and transformation
- [ ] Database design and ETL
- [ ] SQL analysis
- [ ] Exploratory data analysis
- [ ] Statistical analysis
- [ ] Excel analysis and KPI validation
- [ ] Tableau dashboards
- [ ] Executive summary and business recommendations
- [ ] Automated testing and validation
- [ ] Final documentation and README
- [ ] Final release

### Current Progress

- **Phase 0 — Business Understanding:** 100%
- **Phase 1 — Environment and Data Acquisition:** 100%
- **Phase 2 — Data Profiling and Assessment:** 70%
- **UCI Initial Data Profiling:** 100%
- **Current Branch:** `feature/data-preparation`
- **Latest Profiling Commit:** `30df406`

**Next Assignment:** 2.6 — SPARCS Data Profiling