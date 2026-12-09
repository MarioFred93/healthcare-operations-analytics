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
- [ ] Duplicate and primary key validation
- [ ] Categorical value assessment
- [ ] Numerical range validation
- [ ] SPARCS data profiling
- [ ] Data quality report
- [ ] Data dictionary
- [ ] Data cleaning and transformation
- [ ] Database design and ETL
- [ ] SQL analysis
- [ ] Statistical analysis
- [ ] Excel analysis
- [ ] Tableau dashboards
- [ ] Executive summary
- [ ] Final testing and release

**Next assignment:** 2.3 — Duplicate and Primary Key Validation

