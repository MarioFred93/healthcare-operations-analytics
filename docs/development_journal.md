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
| Length of stay | 1 | 14 | 4.40 | 4 | 2.99 |
| Laboratory procedures | 1 | 132 | 43.10 | 44 | 19.67 |
| Procedures | 0 | 6 | 1.34 | 1 | 1.71 |
| Medications | 1 | 81 | 16.02 | 15 | 8.13 |
| Previous outpatient visits | 0 | 42 | 0.37 | 0 | 1.27 |
| Previous emergency visits | 0 | 76 | 0.20 | 0 | 0.93 |
| Previous inpatient visits | 0 | 21 | 0.64 | 0 | 1.26 |
| Number of diagnoses | 1 | 16 | 7.42 | 8 | 1.93 |

### Data Quality Findings

- No missing numerical values were identified in the assessed columns.
- No negative numerical values were identified.
- Zero values represent legitimate observations in several utilization columns.
- Previous healthcare utilization counts demonstrate right-skewed distributions.
- Extreme numerical observations require investigation rather than automatic removal.

### Technical Decisions

- Preserve legitimate zero values.
- Investigate unusual observations before implementing exclusions.
- Use both mean and median values to evaluate numerical distributions.
- Maintain original numerical values during preliminary profiling.

### Business Significance

Numerical profiling establishes preliminary hospital utilization metrics and provides a foundation for investigating relationships between previous healthcare utilization, clinical complexity, hospital length of stay, and readmission outcomes.

### Lessons Learned

- Numerical profiling helps identify potential data quality issues.
- Mean and median values provide different perspectives on distributions.
- Extreme observations are not necessarily incorrect.
- Numerical validation must consider the business meaning of each field.
- Preliminary descriptive statistics do not establish causal relationships.

### Version Control

- Branch: `feature/data-preparation`
- Commit: `30df406`
- Message: `Add categorical and numerical data profiling`
- Status: Completed and pushed to GitHub.

---

## Entry 011 — SPARCS Data Profiling

**Date:** December 10, 2026  
**Assignment:** 2.6  
**Status:** Complete

### Objective

Conduct a comprehensive assessment of the SPARCS dataset to identify structural characteristics, missing information, categorical distributions, numerical ranges, and potential data quality issues.

### Implementation

- Extended the existing data loading function to support optional sample sizes.
- Conducted initial profiling using 10,000 records.
- Evaluated memory requirements using deep memory inspection.
- Verified that the development environment had sufficient memory for full dataset profiling.
- Executed structural, categorical, numerical, and missing-value assessments against the complete dataset.
- Investigated inconsistent data types within the Birth Weight column.

### Dataset Processing

| Metric | Result |
|---|---:|
| Initial sample size | 10,000 |
| Full dataset records | 2,196,737 |
| Original columns | 33 |
| Raw CSV file size | Approximately 931 MB |
| Sample DataFrame memory usage | Approximately 14.8 MB |
| Full DataFrame memory usage | Approximately 3.2 GB |
| Available system memory capacity | 48 GB |

### Verified Findings

| Metric | Result |
|---|---:|
| New York City discharge records | 996,124 |
| Emergency admissions | 1,460,204 |
| Discharges involving emergency department services | 1,377,141 |
| Missing birth weight values | 1,988,915 |
| Explicit unknown birth weight values | 122 |
| Convertible numerical birth weights | 207,700 |
| Average hospital charges | $90,625.43 |
| Average estimated hospital costs | $26,416.58 |
| Median hospital charges | $47,243.79 |
| Median estimated hospital costs | $14,110.45 |

### Challenges and Solutions

The Birth Weight column generated a mixed-data-type warning during ingestion.

I investigated the column by examining its underlying Python data types, value distributions, and numerical conversion results.

The investigation involved:

- Inspecting the column's inferred data type.
- Identifying underlying Python data types using `.map(type)`.
- Examining category frequencies using `.value_counts()`.
- Attempting numerical conversion using `pd.to_numeric()` with `errors="coerce"`.
- Using Boolean filtering to distinguish existing null values from non-null values that could not be converted.

The investigation identified 122 non-null values represented by the classification `UNKN`.

No permanent transformations were applied during profiling.

### Technical Decisions

- Process the complete dataset using the available system memory.
- Preserve the original raw dataset.
- Retain meaningful unknown classifications.
- Preserve top-coded length-of-stay information.
- Investigate extreme financial values rather than automatically removing them.
- Maintain independent UCI and SPARCS analytical pipelines.
- Avoid automatically removing identical SPARCS records because unique source discharge identifiers are unavailable.

### Testing and Validation

- Successfully executed initial sample profiling.
- Successfully executed full dataset profiling.
- Confirmed dataset dimensions against the source portal.
- Verified missing-value distributions.
- Identified mixed numerical and categorical birth weight values.
- Assessed financial ranges and distributions.
- Confirmed that original source files remained unchanged.

### Business Significance

The SPARCS dataset provides a foundation for evaluating hospital costs, discharge volumes, clinical complexity, emergency department utilization, and geographic differences in healthcare resource utilization.

The dataset does not contain patient identifiers suitable for tracking readmissions and will therefore remain analytically independent from the UCI dataset.

### Lessons Learned

- Initial samples may not accurately represent complete dataset distributions.
- Data type warnings can identify underlying data quality issues.
- Numerical conversion can investigate invalid values without permanently modifying source data.
- Missing information and explicit unknown classifications require different treatment.
- Memory profiling supports informed data processing decisions.
- Large datasets require consideration of processing efficiency and downstream reporting limitations.

### Interview Talking Point

During my healthcare analytics project, I profiled a dataset containing approximately 2.2 million inpatient discharge records.

I began with a smaller sample to understand the dataset structure and estimate memory requirements before processing the complete dataset.

During full profiling, I identified a mixed-data-type warning and investigated the affected column using numerical conversion and Boolean filtering.

This allowed me to distinguish existing missing values from explicitly recorded unknown classifications without modifying the original source data.

### Version Control

- Branch: `feature/data-preparation`
- Commit: `4387fd7`
- Message: `Complete SPARCS profiling and data type investigation`
- Status: Completed and pushed to GitHub.

---

## Entry 012 — Data Quality Assessment and Documentation

**Date:** December 10, 2026  
**Assignment:** 2.7  
**Status:** Complete

### Objective

Create a comprehensive data quality report documenting identified issues, analytical limitations, and proposed resolutions across both healthcare datasets.

### Implementation

Created `docs/data_quality_report.md` to document the results of the completed profiling assessments.

The report contains:

1. Executive summary.
2. Dataset overview.
3. Data completeness assessment.
4. Data uniqueness assessment.
5. Data type consistency assessment.
6. Categorical data assessment.
7. Numerical data assessment.
8. Identified issues and proposed resolutions.
9. Analytical limitations.
10. Conclusion.

### Assessment Scope

| Dataset | Records | Original Columns |
|---|---:|---:|
| UCI Diabetes | 101,766 | 50 |
| SPARCS | 2,196,737 | 33 |
| Combined processing scope | 2,298,503 | 83 |

The combined processing scope represents records from two independent datasets rather than a unified patient population.

### Key Findings

- UCI encounter identifiers are unique and non-null.
- UCI patient identifiers repeat across multiple encounters.
- Several UCI columns contain substantial missing information.
- Default Pandas ingestion converts meaningful laboratory classifications into null values.
- SPARCS contains mixed numerical and categorical birth weight information.
- SPARCS length-of-stay information includes top-coded observations.
- Financial variables contain extreme observations and a small number of zero values.
- SPARCS does not contain patient identifiers suitable for readmission tracking.

### Data Quality Dimensions

| Dimension | Assessment |
|---|---|
| Completeness | Missing values and unknown classifications investigated. |
| Uniqueness | UCI encounter and patient identifiers evaluated. |
| Consistency | Data types and categorical representations assessed. |
| Validity | Numerical ranges and unexpected values investigated. |
| Accuracy | Source verification and additional validation required during implementation. |
| Integrity | Preliminary identifier relationships established. |

### Technical Decisions

- Document data quality issues before implementing transformations.
- Preserve original source information.
- Avoid unsupported data imputation.
- Establish column-specific missing-value treatment.
- Investigate unusual observations before excluding records.
- Maintain independent analytical models for both datasets.
- Prioritize issues according to their potential analytical impact.

### Business Significance

Documenting data quality issues before analysis reduces the risk of producing misleading KPIs, unsupported recommendations, and inconsistent analytical results.

The report establishes the requirements that will guide the data cleaning and transformation phase.

### Lessons Learned

Data quality assessment involves more than identifying missing or duplicate values. It requires understanding the business meaning of each field and evaluating how data limitations affect analytical reliability.

Documenting these issues before cleaning provides a structured foundation for reproducible transformations and validation.

### Interview Talking Point

Before implementing data cleaning, I created a comprehensive data quality assessment covering more than 2.29 million records across two independent healthcare datasets.

I documented missing information, identifier integrity, inconsistent data types, categorical distributions, numerical ranges, and analytical limitations.

The assessment helped establish transformation requirements while ensuring that meaningful unknown classifications and legitimate observations were preserved.

### Completion Checklist

- [x] Data quality findings documented.
- [x] Identified issues categorized.
- [x] Proposed resolutions documented.
- [x] Analytical limitations documented.
- [x] Source references included.
- [x] Data quality report reviewed.
- [x] Data quality report committed to GitHub.

### Version Control

- Branch: `feature/data-preparation`
- Commit: `96c887b`
- Message: `Document comprehensive data quality assessment`
- Status: Completed and pushed to GitHub.

---

## Entry 013 — Data Dictionary Development

**Date:** December 10, 2026  
**Assignment:** 2.8  
**Status:** Complete — Pre-cleaning version

### Objective

Develop a centralized technical reference defining source fields, expected database types, proposed transformations, analytical variables, and KPI calculations.

### Implementation

Created `docs/data_dictionary.md` to establish consistent documentation standards across both datasets.

The document includes:

- Dataset descriptions and record granularity.
- Original source column definitions.
- Expected PostgreSQL data types.
- Missing-value representations.
- Proposed transformation requirements.
- Derived analytical variables.
- KPI definitions.
- Data integrity standards.
- Column naming conventions.
- Data governance requirements.
- Source references and version history.

### Documentation Results

| Deliverable | Result |
|---|---:|
| UCI source fields documented | 50 |
| SPARCS source fields documented | 33 |
| Total original fields documented | 83 |
| Proposed derived variables | 25 |
| Proposed KPI definitions | 20 |
| Documentation version | 1.0 |

### Technical Decisions

- Use snake_case naming conventions for processed data and database structures.
- Preserve formatted identifiers and diagnosis codes as strings.
- Use fixed-precision numerical types for financial information.
- Establish Boolean indicators for selected analytical classifications.
- Maintain separate analytical structures for UCI and SPARCS.
- Preserve original classifications when creating derived variables.
- Establish consistent KPI denominators and eligibility rules.
- Maintain traceability between source fields and transformed fields.

### Proposed Database Standards

| Data Type | Intended Use |
|---|---|
| BIGINT | Unique identifiers and generated keys |
| INTEGER | Aggregated counts and numerical measurements |
| SMALLINT | Smaller numerical counts and classification codes |
| VARCHAR | Categorical information and formatted identifiers |
| BOOLEAN | Derived analytical indicators |
| NUMERIC(15,2) | Financial information |

### Challenges and Solutions

The datasets contain different record granularities, classification systems, reporting periods, and analytical capabilities.

To address these differences, I documented each dataset independently and established dataset-specific derived variables and KPI definitions.

Source field definitions, classification mappings, database types, and transformation rules remain subject to final verification during implementation.

### Business Significance

The data dictionary establishes a consistent technical foundation for data preparation, PostgreSQL database development, SQL analysis, statistical analysis, Excel verification, and Tableau reporting.

Documented KPI definitions will help ensure that analytical results remain consistent across different tools when equivalent filters and eligibility rules are applied.

### Lessons Learned

- Data dictionaries establish consistency between data engineering and analytical reporting.
- Database data types should reflect the meaning of the data rather than its initial inferred type.
- KPI definitions must specify appropriate populations and denominators.
- Derived variables must remain traceable to their original source fields.
- Technical documentation should evolve alongside the implementation.
- Independent datasets should not be combined without compatible identifiers and appropriate analytical justification.

### Interview Talking Point

I developed a pre-cleaning data dictionary covering 83 original fields across two healthcare datasets.

The documentation included proposed database types, missing-value standards, transformation requirements, 25 derived variables, and 20 KPI definitions.

This established a consistent foundation for implementing reproducible data pipelines and reconciling analytical results across Python, PostgreSQL, Excel, and Tableau.

### Completion Checklist

- [x] All UCI source fields documented.
- [x] All SPARCS source fields documented.
- [x] Proposed database data types documented.
- [x] Proposed derived variables documented.
- [x] KPI definitions documented.
- [x] Missing-value standards documented.
- [x] References included.
- [x] Data dictionary reviewed and corrected.
- [x] Data dictionary committed to GitHub.

### Version Control

- Branch: `feature/data-preparation`
- Commit: `abd2c60`
- Message: `Document source fields, derived variables and KPI definitions`
- Status: Completed and pushed to GitHub.

---

## Phase 2 — Completion Summary

**Completion Date:** December 10, 2026  
**Status:** Complete  
**Completion:** 100%

### Assignment Results

| Assignment | Description | Status |
|---|---|---|
| 2.1 | Initial dataset structure assessment | Complete |
| 2.2 | Missing-value assessment | Complete |
| 2.2.1 | Data ingestion investigation | Complete |
| 2.3 | Duplicate and primary key validation | Complete |
| 2.3.1 | Code refactoring and modularization | Complete |
| 2.4 | Categorical data profiling | Complete |
| 2.5 | Numerical data profiling | Complete |
| 2.6 | SPARCS data profiling | Complete |
| 2.7 | Data quality report | Complete |
| 2.8 | Data dictionary | Complete |

### Completed Deliverables

| File | Purpose | Status |
|---|---|---|
| src/data_profiling.py | Reusable data profiling operations | Complete |
| docs/data_quality_report.md | Comprehensive data quality assessment | Complete |
| docs/data_dictionary.md | Pre-cleaning technical reference | Complete |
| docs/development_journal.md | Development history and technical decisions | Updated |

### Phase 2 Version Control History

| Commit | Description |
|---|---|
| 17daf7b | Implement initial data profiling and missing value investigation |
| a1a89b6 | Document project development and initial data profiling findings |
| 1b9579c | Add duplicate and primary key validation |
| 2ef0992 | Refactor data profiling into reusable functions |
| 30df406 | Add categorical and numerical data profiling |
| fce1b5b | Document identifier validation, refactoring and profiling findings |
| 4387fd7 | Complete SPARCS profiling and data type investigation |
| 96c887b | Document comprehensive data quality assessment |
| abd2c60 | Document source fields, derived variables and KPI definitions |

### Phase 2 Accomplishments

- Profiled 2,298,503 records across two independent healthcare datasets.
- Documented 83 original source fields.
- Developed reusable Python profiling functions.
- Validated UCI patient and encounter identifiers.
- Investigated missing-value representations.
- Identified inconsistent data types.
- Assessed categorical and numerical distributions.
- Documented data quality issues and proposed resolutions.
- Established 25 proposed derived variables.
- Established 20 proposed KPI definitions.
- Maintained Git version control throughout development.
- Preserved original raw datasets.

### Phase 2 Acceptance Criteria

- [x] Both complete datasets successfully profiled.
- [x] Dataset dimensions verified.
- [x] Missing-value representations investigated.
- [x] UCI identifier integrity assessed.
- [x] Categorical distributions evaluated.
- [x] Numerical ranges evaluated.
- [x] Mixed-data-type issues investigated.
- [x] Data quality findings documented.
- [x] Pre-cleaning data dictionary completed.
- [x] Analytical limitations documented.
- [x] Profiling code and primary deliverables committed to GitHub.

### Outstanding Implementation Requirements

The completion of Phase 2 does not indicate that the datasets have been cleaned or that the proposed transformations have been implemented.

The following requirements will be addressed during subsequent phases:

- Final verification of source definitions and classification mappings.
- Implementation of column-specific missing-value handling.
- Standardization of data types and column names.
- Diagnosis category development.
- Readmission eligibility rules.
- Derived variable implementation.
- Automated validation and regression testing.
- Database schema development.
- Record count and financial reconciliation.

The README checkpoint update and final journal commit remain pending.

---

## Current Project Status

### Completed Tasks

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
- [x] SPARCS data profiling
- [x] Data quality report
- [x] Data dictionary
- [x] Phase 2 technical acceptance

### Remaining Tasks

- [ ] Phase 2 README checkpoint update
- [ ] Phase 2 journal and README commit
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

### Project Phase Progress

| Phase | Description | Progress | Status |
|---|---|---:|---|
| 0 | Business Understanding | 100% | Complete |
| 1 | Environment and Data Acquisition | 100% | Complete |
| 2 | Data Profiling and Quality Assessment | 100% | Complete |
| 3 | Data Cleaning and Transformation | 0% | Next |
| 4 | PostgreSQL Database Design and ETL | 0% | Pending |
| 5 | SQL Analysis | 0% | Pending |
| 6 | Exploratory Data Analysis | 0% | Pending |
| 7 | Statistical Analysis | 0% | Pending |
| 8 | Excel Analysis and KPI Validation | 0% | Pending |
| 9 | Tableau Dashboard Development | 0% | Pending |
| 10 | Executive Summary and Recommendations | 0% | Pending |
| 11 | Final Testing, Documentation and Release | 0% | Pending |

### Current Development Information

- **Current branch:** `feature/data-preparation`
- **Latest confirmed commit:** `abd2c60`
- **Latest completed phase:** Phase 2
- **Next development phase:** Phase 3
- **Raw records profiled:** 2,298,503
- **Original fields documented:** 83
- **Proposed derived variables:** 25
- **Proposed KPI definitions:** 20

---

## Next Phase — Data Cleaning and Transformation

### Objective

Develop reproducible Python data cleaning pipelines that transform the original healthcare datasets into validated, standardized datasets suitable for PostgreSQL ingestion and analytical reporting.

### Planned Activities

- Establish data cleaning script structure.
- Implement controlled CSV ingestion.
- Standardize column names.
- Implement missing-value handling.
- Standardize categorical classifications.
- Correct inconsistent data types.
- Validate numerical ranges.
- Develop diagnosis categories.
- Implement derived analytical variables.
- Establish readmission eligibility rules.
- Export processed datasets.
- Implement automated data validation.
- Reconcile raw and processed dataset counts.
- Update technical documentation.

**Next Assignment:** 3.1 — Data Cleaning Pipeline Setup

**Project Status:** Active development