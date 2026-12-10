# Healthcare Operations and Patient Analytics

**Author:** Mario Frederick  
**Project:** XYZ Health and Hospital Network  
**Status:** Active Development  
**Current Phase:** Phase 3 — Data Cleaning and Transformation

## Project Overview

Leadership at XYZ Health and Hospital Network is requesting a data analysis to identify patient populations with high readmission rates within a 30-day window and better understand how hospital resources are being allocated and utilized.

The findings could potentially highlight areas of improvement in discharge planning, patient follow-up, and resource allocation while identifying opportunities to reduce unnecessary hospital stays and associated costs.

This project will quantify key performance indicators (KPIs) and identify patterns and factors associated with early and frequent patient readmissions, providing leadership with a clearer understanding of where operational improvements may be needed.

The project uses two independent healthcare datasets containing a combined total of 2,298,503 records to investigate hospital readmissions, patient characteristics, healthcare utilization, clinical complexity, and estimated hospital costs.

Python will be used to clean, transform, and validate the data before storing it in PostgreSQL. SQL will be used to query the data, identify patterns, and calculate KPIs. Python will also support statistical analysis, while Excel will be used to independently verify KPIs. Tableau will visualize the findings to support informed business decisions.

## Business Objectives

1. Identify and compare early readmission rates across medical conditions, patient populations, and discharge dispositions.

2. Evaluate hospital resource utilization and investigate potential financial improvement opportunities using estimated hospital costs and charges.

3. Analyze average, median, and total lengths of hospital stays across patient populations and medical conditions.

4. Identify demographic characteristics and previous healthcare utilization patterns associated with early readmissions.

5. Examine relationships between medication changes and early patient readmissions to identify patient populations that may benefit from further investigation.

6. Evaluate hospital costs and resource utilization across geographic regions, diagnosis categories, admission types, and severity classifications.

7. Develop evidence-based operational recommendations supported by validated analytical findings.

## Stakeholders

### Chief Operating Officer (COO)

Use hospital utilization metrics to make informed decisions about resource allocation, operational efficiency, and potential reductions in operational expenses.

Key areas of interest:

- Average and median length of stay
- Total inpatient days
- Hospital resource utilization
- Estimated hospital costs
- Financial variation across clinical categories
- Emergency department utilization

### Director of Patient Services

Use patient readmission patterns and demographic insights to inform operational planning, investigate discharge planning protocols, and identify opportunities for more effective outpatient follow-up care.

Key areas of interest:

- Early readmission rates
- Patient demographics
- Previous healthcare utilization
- Discharge dispositions
- Repeat patient encounters
- Potential outpatient follow-up opportunities

### Quality Improvement Department

Evaluate factors associated with patient readmissions, investigate potential opportunities for improvement, and develop evidence-based strategies for improving healthcare operations.

Key areas of interest:

- Early readmissions
- Medication changes
- Patient medical conditions
- Discharge dispositions
- Clinical complexity
- Data quality and analytical reliability

## Data Sources

### UCI Diabetes 130-US Hospitals (1999–2008)

The primary dataset supports historical encounter-level analysis of hospital readmissions, patient demographics, medication changes, diagnoses, and previous healthcare utilization.

| Metric | Result |
|---|---:|
| Hospital encounters | 101,766 |
| Unique patients | 71,518 |
| Original columns | 50 |
| Patients with multiple encounters | 16,773 |
| Additional patient encounters | 30,248 |

Source: [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008)

### New York State SPARCS — 2024

The secondary dataset supports analysis of inpatient discharge volumes, hospital costs, charges, geographic distributions, clinical complexity, and healthcare resource utilization.

| Metric | Result |
|---|---:|
| Inpatient discharge records | 2,196,737 |
| Original columns | 33 |
| New York City discharge records | 996,124 |
| Raw dataset size | Approximately 931 MB |

Source: [New York State Department of Health](https://health.data.ny.gov/d/sf4k-39ay)

### Combined Data Processing Scope

| Dataset | Records | Original Fields |
|---|---:|---:|
| UCI Diabetes | 101,766 | 50 |
| NYS SPARCS | 2,196,737 | 33 |
| **Total** | **2,298,503** | **83** |

Both datasets will be processed through independent analytical pipelines and database structures.

The combined record count represents the project's data processing scope rather than a unified patient population.

## Key Performance Indicators

### Readmission and Patient Utilization

- Total hospital encounters
- Unique patients
- Early readmission rate
- Average and median length of stay
- Total inpatient days
- Repeat patient rate
- Additional patient encounters
- Average procedures per encounter
- Medication change rate

### Hospital Operations and Financial Performance

- Total inpatient discharges
- Total estimated hospital costs
- Average estimated cost per discharge
- Median estimated cost per discharge
- Total hospital charges
- Emergency admission rate
- Emergency department utilization rate
- High severity discharge rate
- Average length-of-stay lower bound
- Total inpatient days lower bound

Detailed KPI definitions, denominators, and proposed analytical variables are documented in the [Data Dictionary](docs/data_dictionary.md).

## Preliminary Data Profiling Findings

The following results were obtained during initial data profiling before implementing data cleaning and analytical eligibility rules.

### UCI Diabetes

| Metric | Preliminary Result |
|---|---:|
| Early readmission encounters | 11,357 |
| Preliminary early readmission rate | 11.16% |
| Average length of stay | 4.40 days |
| Median length of stay | 4 days |
| Encounters with medication changes | 47,011 |
| Encounters with prescribed diabetes medication | 78,363 |
| Duplicate encounter identifiers | 0 |
| Missing encounter identifiers | 0 |

The preliminary early readmission rate uses all recorded encounters as its denominator. The final KPI may differ after eligibility criteria and discharge-related exclusions are implemented.

### NYS SPARCS

| Metric | Preliminary Result |
|---|---:|
| Emergency admissions | 1,460,204 |
| Discharges involving emergency department services | 1,377,141 |
| Average hospital charges | $90,625.43 |
| Median hospital charges | $47,243.79 |
| Average estimated hospital costs | $26,416.58 |
| Median estimated hospital costs | $14,110.45 |

These findings represent preliminary descriptive statistics rather than finalized analytical conclusions or business recommendations.

## Data Quality Assessment

A comprehensive data quality assessment was completed across both datasets before implementing data transformations.

The assessment included:

- Dataset structure and data types
- Missing-value identification
- Missing-value representation investigation
- Duplicate and primary key validation
- Categorical distributions
- Numerical range validation
- Mixed-data-type investigation
- Memory usage assessment
- Analytical limitations

### Identified Data Quality Issues

- Multiple representations of missing information within the UCI dataset.
- Automatic conversion of meaningful laboratory classifications into null values during Pandas ingestion.
- High missing-value percentages in selected demographic and administrative fields.
- Mixed numerical and categorical values within the SPARCS Birth Weight column.
- Top-coded length-of-stay classifications.
- Missing facility and geographic information.
- Extreme financial observations requiring investigation.
- Zero-cost and zero-charge observations requiring validation.

All identified issues and proposed resolutions are documented in the [Data Quality Report](docs/data_quality_report.md).

## Analytical Limitations

- The UCI dataset represents historical diabetes-related hospital encounters from 1999–2008 and is not representative of all current hospital populations.
- The UCI dataset does not contain exact readmission dates or hospital financial information.
- Previous healthcare utilization counts in UCI represent the preceding year rather than the preceding 30 days.
- Neither dataset provides detailed discharge planning or outpatient follow-up service records.
- SPARCS does not provide patient identifiers suitable for tracking individual readmissions.
- SPARCS length-of-stay values include top-coded observations.
- Hospital charges and estimated hospital costs represent different financial measures.
- The datasets cannot be joined at the patient level.
- Actual readmission costs cannot be calculated by combining the two datasets.
- Statistical associations do not establish causal relationships.

Findings will support exploratory operational analysis rather than individual clinical recommendations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data profiling, cleaning, transformation, validation, and statistical analysis. |
| Pandas | Data manipulation, profiling, and transformation. |
| NumPy | Numerical operations and analytical calculations. |
| SciPy | Statistical analysis and hypothesis testing. |
| Matplotlib | Exploratory data visualization. |
| Seaborn | Statistical data visualization. |
| PostgreSQL | Relational database management and structured data storage. |
| SQL | Data querying, aggregation, and KPI calculations. |
| SQLAlchemy | Python database connectivity and integration. |
| Psycopg | PostgreSQL connectivity. |
| DBeaver | Database administration and SQL development. |
| Excel | Independent KPI verification and analytical reporting. |
| Tableau Public | Interactive dashboards and data visualization. |
| Jupyter Notebook | Exploratory data analysis and statistical analysis. |
| Pytest | Automated testing and validation. |
| PyCharm | Python development and debugging. |
| Git | Version control and branch management. |
| GitHub | Repository hosting and project documentation. |

## Planned Data Pipeline

```text
UCI Diabetes                 NYS SPARCS
     |                            |
     v                            v
Raw Data Storage             Raw Data Storage
     |                            |
     v                            v
Python Data Profiling        Python Data Profiling
     |                            |
     v                            v
Cleaning & Transformation    Cleaning & Transformation
     |                            |
     v                            v
Data Validation              Data Validation
     |                            |
     v                            v
Processed Dataset            Processed Dataset
     |                            |
     v                            v
PostgreSQL UCI Schema        PostgreSQL SPARCS Schema
     |                            |
     v                            v
SQL Analysis                 SQL Analysis
     |                            |
     +-------------+--------------+
                   |
                   v
         Independent Analytical Results
                   |
                   v
        Excel KPI Verification
                   |
                   v
          Tableau Dashboards
                   |
                   v
        Executive Summary and
        Business Recommendations
```

The datasets will remain independent throughout processing and analysis. Their findings will be presented together at the reporting level without unsupported record-level joins.

## Project Structure

| Directory/File | Purpose |
|---|---|
| `data/raw/` | Stores original, unmodified datasets. |
| `data/processed/` | Stores cleaned, transformed, and validated datasets. |
| `notebooks/` | Contains exploratory and statistical analysis notebooks. |
| `src/` | Contains reusable Python scripts, ETL processes, validation functions, and helper functions. |
| `sql/` | Contains database schemas and analytical SQL queries. |
| `dashboards/` | Contains Tableau dashboards and supporting visualizations. |
| `reports/` | Contains analytical findings, Excel reports, executive summaries, and business recommendations. |
| `docs/` | Contains business requirements, technical documentation, data dictionaries, and development journals. |
| `tests/` | Contains automated tests for data quality, accuracy, and code functionality. |
| `.gitignore` | Defines files and directories excluded from version control. |
| `requirements.txt` | Records Python dependencies and package versions. |
| `README.md` | Provides the project overview, objectives, structure, and documentation. |

The project structure includes directories intended for subsequent development phases.

## Project Documentation

| Document | Description | Status |
|---|---|---|
| [Data Quality Report](docs/data_quality_report.md) | Comprehensive assessment of data quality issues, limitations, and proposed resolutions. | Complete |
| [Data Dictionary](docs/data_dictionary.md) | Documentation of 83 original fields, 25 proposed derived variables, 20 KPI definitions, and data standards. | Pre-cleaning version complete |
| [Development Journal](docs/development_journal.md) | Development history, implementation decisions, challenges, testing results, and lessons learned. | Active |
| [Data Profiling Script](src/data_profiling.py) | Reusable Python functions for structural, categorical, numerical, and missing-value assessments. | Complete |

## Development Environment

| Component | Configuration |
|---|---|
| Operating system | macOS |
| Architecture | Apple Silicon (ARM64) |
| System memory | 48 GB |
| Python | 3.12.16 |
| PostgreSQL | 17.12 |
| Environment management | Python virtual environment |
| Development IDE | PyCharm |
| Database management | DBeaver |
| Version control | Git and GitHub |

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/MarioFred93/healthcare-operations-analytics.git
cd healthcare-operations-analytics
```

During active development, completed profiling work is available on the `feature/data-preparation` branch.

```bash
git switch feature/data-preparation
```

### 2. Create and activate a virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Create the required data directories

```bash
mkdir -p data/raw/uci_diabetes
mkdir -p data/raw/sparcs
mkdir -p data/processed
```

### 5. Download the source datasets

Download the datasets using the links provided in the Data Sources section.

Organize the source files as follows:

```text
data/
├── raw/
│   ├── uci_diabetes/
│   │   ├── diabetic_data.csv
│   │   └── IDS_mapping.csv
│   └── sparcs/
│       └── hospital_inpatient_discharges_2024.csv
└── processed/
```

Raw datasets are excluded from version control to preserve source data integrity and avoid storing large data files in the repository.

### 6. Execute data profiling

From the project root directory:

```bash
python src/data_profiling.py
```

Full dataset profiling requires sufficient system memory. The SPARCS DataFrame used approximately 3.2 GB during profiling, excluding additional processing overhead.

Installation instructions will be updated as the cleaning pipeline and PostgreSQL integration are developed.

## Version Control Strategy

The project follows a feature-branch development workflow.

| Branch | Purpose |
|---|---|
| `main` | Stable project releases. |
| `develop` | Integration of completed development features. |
| `feature/data-preparation` | Data profiling, cleaning, and transformation. |
| `feature/database-sql` | Planned PostgreSQL integration and SQL analysis. |
| `feature/statistical-analysis` | Planned exploratory and statistical analysis. |
| `feature/dashboard-reporting` | Planned dashboard development and analytical reporting. |

Feature branches will be integrated following implementation, testing, and review.

## Project Status

| Phase | Description | Status |
|---|---|---|
| 0 | Business Understanding | Complete |
| 1 | Environment and Data Acquisition | Complete |
| 2 | Data Profiling and Quality Assessment | Complete |
| 3 | Data Cleaning and Transformation | Next |
| 4 | PostgreSQL Database Design and ETL | Pending |
| 5 | SQL Analysis | Pending |
| 6 | Exploratory Data Analysis | Pending |
| 7 | Statistical Analysis | Pending |
| 8 | Excel Analysis and KPI Validation | Pending |
| 9 | Tableau Dashboard Development | Pending |
| 10 | Executive Summary and Recommendations | Pending |
| 11 | Final Testing, Documentation and Release | Pending |

## Completed Milestones

- [x] Established business objectives and stakeholder requirements.
- [x] Configured the development environment.
- [x] Initialized the GitHub repository.
- [x] Evaluated and selected healthcare datasets.
- [x] Acquired and organized original source datasets.
- [x] Profiled 2,298,503 records across two independent datasets.
- [x] Developed reusable Python profiling functions.
- [x] Validated UCI patient and encounter identifiers.
- [x] Investigated missing-value representations.
- [x] Investigated inconsistent data types.
- [x] Completed categorical and numerical profiling.
- [x] Completed the data quality report.
- [x] Documented all 83 original source fields.
- [x] Established 25 proposed derived analytical variables.
- [x] Established 20 proposed KPI definitions.
- [x] Completed Phase 2 technical requirements.
- [ ] Implement data cleaning and transformation.
- [ ] Implement automated data validation.
- [ ] Develop PostgreSQL database structures.
- [ ] Implement ETL pipelines.
- [ ] Develop analytical SQL queries.
- [ ] Conduct exploratory data analysis.
- [ ] Conduct statistical analysis and hypothesis testing.
- [ ] Verify KPIs using Excel.
- [ ] Develop Tableau dashboards.
- [ ] Produce executive summary and business recommendations.
- [ ] Complete final testing and documentation.
- [ ] Publish stable project release.

## Next Phase — Data Cleaning and Transformation

The next phase will focus on developing reproducible Python data cleaning pipelines for both healthcare datasets.

Planned activities include:

- Controlled CSV ingestion
- Column name standardization
- Column-specific missing-value handling
- Data type standardization
- Categorical value validation
- Numerical range validation
- Diagnosis category development
- Derived analytical variable implementation
- Readmission eligibility rules
- Processed dataset generation
- Automated data validation
- Record count reconciliation

Source field definitions, classification mappings, and proposed transformation rules will be verified before implementation.

## Disclaimer

XYZ Health and Hospital Network is a fictional organization created for this portfolio project.

This project uses publicly available healthcare datasets for educational and analytical purposes. It is not affiliated with an actual hospital network and does not provide clinical advice.

## Author

**Mario Frederick**

Computer Science Graduate | Data Analytics and Data Engineering Portfolio

GitHub: [MarioFred93](https://github.com/MarioFred93)

---

**Last updated:** December 10, 2026  
**Project status:** Active development  
**Latest completed phase:** Phase 2 — Data Profiling and Quality Assessment