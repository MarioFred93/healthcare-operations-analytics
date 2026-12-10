# Healthcare Operations Analytics — Data Quality Report

**Author:** Mario Frederick
**Date:** December 10, 2026
**Version:** 1.0
**Status:** Pre-cleaning assessment
**Project:** XYZ Health and Hospital Network

## 1. Executive Summary

The purpose of this data quality assessment is to evaluate the completeness, consistency, accuracy, and reliability of the datasets selected for the XYZ Health and Hospital Network Healthcare Operations Analytics project.

Two independent healthcare datasets were assessed using Python and Pandas:

- UCI Diabetes 130-US Hospitals dataset: 101,766 encounter records and 50 columns.
- New York State SPARCS 2024 dataset: 2,196,737 inpatient discharge records and 33 columns.

A total of 2,298,503 records were successfully loaded and profiled across both datasets.

The assessment identified several data quality concerns, including missing values, inconsistent data types, unknown categorical values, extreme financial values, and inconsistent representations of missing information.

The UCI dataset demonstrated strong identifier integrity, with no duplicate encounter identifiers or missing patient identifiers. The SPARCS dataset does not provide unique patient or encounter identifiers, limiting record-level integrity validation.

Both datasets are suitable for further analysis, provided that the identified data quality concerns are addressed during the data cleaning phase and their limitations are documented.

No source records were modified or removed during the profiling process.

## 2. Dataset Overview

### 2.1 UCI Diabetes 130-US Hospitals Dataset

| Attribute | Description |
|---|---|
| Source | UCI Machine Learning Repository |
| Reporting period | 1999–2008 |
| Total records | 101,766 |
| Total columns | 50 |
| Unique patients | 71,518 |
| Record granularity | Individual hospital encounter |
| Primary identifier | encounter_id |
| Patient identifier | patient_nbr |
| Memory usage | 192.9 MB |

**Business purpose**

This dataset will support the analysis of hospital readmissions, patient demographics, previous healthcare utilization, medication changes, and inpatient length of stay.

### 2.2 New York State SPARCS Dataset

| Attribute | Description |
|---|---|
| Source | New York State Department of Health |
| Reporting period | 2024 |
| Total records | 2,196,737 |
| Total columns | 33 |
| Record granularity | Individual inpatient discharge |
| Geographic coverage | New York State |
| Unique patient identifier | Not available |
| Unique encounter identifier | Not available |
| Memory usage | Approximately 3.2 GB |

**Business purpose**

This dataset will support the analysis of hospital costs, charges, resource utilization, admission types, severity of illness, discharge dispositions, and geographic differences.

### 2.3 Combined Project Scope

The project contains 2,298,503 records across two independent datasets.

Both datasets will be processed and analyzed separately because they represent different populations, reporting periods, and data collection methodologies.

The datasets cannot be joined at the patient or encounter level. Findings from each dataset will provide complementary perspectives on healthcare operations without implying a direct relationship between individual records.

## 3. Data Completeness

Data completeness was evaluated by identifying standard null values, question mark placeholders, and explicit unknown values. Missing-value counts and percentages were calculated independently for each dataset.

### 3.1 UCI Diabetes Dataset

| Column | Missing or Placeholder Count | Percentage |
|---|---:|---:|
| weight | 98,569 | 96.86% |
| max_glu_serum | 96,420 | 94.75% |
| A1Cresult | 84,748 | 83.28% |
| medical_specialty | 49,949 | 49.08% |
| payer_code | 40,256 | 39.56% |
| race | 2,273 | 2.23% |
| diag_3 | 1,423 | 1.40% |
| diag_2 | 358 | 0.35% |
| diag_1 | 21 | 0.02% |

#### Key Findings

- Nine columns contained recognized null values or question mark placeholders.
- Both patient and encounter identifiers were complete.
- The readmission outcome column contained no missing values.
- Pandas automatically interpreted the literal value `None` in the glucose and A1C result columns as missing.
- The original meaning of `None` must be preserved and verified against the source documentation.

#### Business Impact

High levels of missing information may limit the reliability of analyses involving patient weight, laboratory results, medical specialties, and insurance classifications.

Missing demographic and diagnosis information must also be considered when calculating group-level performance metrics.

### 3.2 SPARCS Dataset

| Column | Null Count | Percentage |
|---|---:|---:|
| Birth Weight | 1,988,915 | 90.54% |
| Payment Typology 3 | 1,956,699 | 89.07% |
| Payment Typology 2 | 1,204,408 | 54.83% |
| CCSR Procedure Code | 643,764 | 29.31% |
| CCSR Procedure Description | 643,764 | 29.31% |
| Zip Code | 41,972 | 1.91% |
| Health Service Area | 5,295 | 0.24% |
| Hospital County | 5,295 | 0.24% |
| Operating Certificate Number | 5,295 | 0.24% |
| Permanent Facility Id | 5,295 | 0.24% |
| Payment Typology 1 | 227 | 0.01% |

#### Key Findings

- Eleven columns contained recognized null values.
- No question mark placeholders were identified.
- Birth Weight contained an additional 122 records represented by `UNKN`.
- Total Charges, Total Costs, and Length of Stay contained no recognized null values.
- Missing secondary and tertiary payment information may indicate that additional payment sources were not applicable.
- Missing birth weights may reflect records unrelated to newborn care.

#### Business Impact

Missing geographic and facility information may limit hospital-level and regional comparisons. However, these records may remain suitable for statewide analysis.

The completeness of financial and length-of-stay fields supports further operational analysis, subject to additional validity checks.

### 3.3 Proposed Missing-Value Strategy

During the data cleaning phase:

- Standardize inconsistent missing-value representations.
- Distinguish unknown, unavailable, and non-applicable information where supported by source documentation.
- Preserve records whenever possible.
- Avoid replacing missing numerical values with zero.
- Document exclusions and their impact on KPI denominators.
- Compare missing-value counts before and after cleaning.

No records or columns were removed during the data completeness assessment.

## 4. Data Uniqueness and Integrity

### 4.1 UCI Diabetes Dataset

The UCI dataset was evaluated for duplicate records, identifier completeness, and patient-to-encounter relationships.

| Validation Check | Result |
|---|---:|
| Total encounter records | 101,766 |
| Duplicate rows | 0 |
| Duplicate encounter identifiers | 0 |
| Missing encounter identifiers | 0 |
| Missing patient identifiers | 0 |
| Unique encounters | 101,766 |
| Unique patients | 71,518 |
| Patients with multiple encounters | 16,773 |
| Patients with a single encounter | 54,745 |
| Encounters beyond the first encounter per patient | 30,248 |

#### Key Findings

- The `encounter_id` column is suitable for use as a primary key.
- The `patient_nbr` column contains repeated values because individual patients may have multiple hospital encounters.
- Approximately 23.45% of unique patients have multiple recorded encounters.
- No duplicate records require removal based on the profiling results.

Multiple encounters associated with the same patient do not automatically represent hospital readmissions within 30 days.

### 4.2 SPARCS Dataset

The SPARCS dataset contains 2,196,737 inpatient discharge records but does not provide unique patient or encounter identifiers.

#### Key Findings

- Patient-level uniqueness cannot be established.
- Individual patient encounters cannot be linked across hospital visits.
- Facility identifiers identify healthcare facilities rather than individual discharge records.
- Identical records may represent separate legitimate hospital discharges.
- Automatic duplicate removal could result in inaccurate discharge counts and financial metrics.

### 4.3 Proposed Database Integrity Strategy

During database development:

- Establish `encounter_id` as the primary key for UCI encounter records.
- Establish `patient_nbr` as the primary key in a separate patient table.
- Use `patient_nbr` as a foreign key in the encounter table.
- Generate a surrogate primary key for SPARCS discharge records.
- Validate primary key uniqueness and foreign key relationships.
- Reconcile record counts before and after database ingestion.
- Maintain separate database structures for both datasets.

A generated SPARCS primary key will uniquely identify database rows but will not establish unique patient identities or verify source-record uniqueness.

### 4.4 Business Impact

Maintaining data integrity is essential for accurately calculating hospital utilization, patient counts, readmission rates, and financial metrics.

Incorrect duplicate removal or database relationships could result in underreported or inflated performance indicators, potentially affecting operational decisions and resource allocation.

## 5. Data Type Consistency

Data types were assessed to ensure that numerical calculations, categorical comparisons, database relationships, and data transformations can be performed reliably.

### 5.1 UCI Diabetes Dataset

The initial profiling identified the following data types across 50 columns:

| Data Type | Column Count |
|---|---:|
| Integer (int64) | 13 |
| String (str) | 37 |
| Total | 50 |

#### Identified Concerns

- Pandas automatically interpreted the literal value `None` as a null value in the `max_glu_serum` and `A1Cresult` columns.
- Diagnosis codes must remain strings because they may contain alphabetical characters and decimal points.
- Admission, discharge, and admission source identifiers are stored as integers but represent categorical classifications rather than numerical measurements.
- Age and weight are represented as grouped ranges rather than individual numerical measurements.

### 5.2 SPARCS Dataset

The full dataset profiling identified the following data types across 33 columns:

| Data Type | Column Count |
|---|---:|
| Integer (int64) | 4 |
| Float (float64) | 4 |
| String (str) | 24 |
| Object | 1 |
| Total | 33 |

#### Birth Weight Investigation

During full dataset ingestion, Pandas generated a `DtypeWarning` indicating mixed data types within the Birth Weight column.

Further investigation identified numerical values, numerical strings, missing values, and explicit unknown values.

| Classification | Record Count |
|---|---:|
| Existing missing values | 1,988,915 |
| Convertible numerical values | 207,700 |
| Unknown values (UNKN) | 122 |
| Total | 2,196,737 |

Numerical conversion was tested using `pd.to_numeric()` with the `errors="coerce"` parameter. The original column was preserved during testing.

#### Additional Data Type Concerns

- Length of Stay is stored as a string because the column includes the top-coded value `120+`.
- Facility identifiers are represented as floating-point values due to the presence of missing information.
- ZIP codes must remain strings to preserve their formatting.
- Financial fields require appropriate decimal precision when stored in PostgreSQL.

### 5.3 Proposed Data Type Transformations

| Dataset | Column | Proposed Transformation |
|---|---|---|
| UCI | encounter_id | Integer identifier |
| UCI | patient_nbr | Integer identifier |
| UCI | diag_1, diag_2, diag_3 | String |
| UCI | max_glu_serum, A1Cresult | Preserve original categorical meaning |
| SPARCS | Birth Weight | Nullable numerical type with unknown-value tracking |
| SPARCS | Length of Stay | Numerical lower-bound value with top-coded indicator |
| SPARCS | Facility identifiers | Nullable identifier type |
| SPARCS | Zip Code | String |
| SPARCS | Total Charges | Fixed-precision decimal |
| SPARCS | Total Costs | Fixed-precision decimal |

### 5.4 Business Impact

Inconsistent data types can produce incorrect aggregations, inaccurate filtering, failed database imports, and misleading statistical results.

Standardizing data types will improve analytical reliability, database compatibility, and reproducibility.

All proposed transformations will be implemented and validated during the data cleaning and database development phases. No permanent transformations were performed during profiling.

## 6. Categorical Data Assessment

Categorical variables were evaluated using unique values, distinct value counts, frequency distributions, and percentage distributions.

The purpose of this assessment was to identify unexpected classifications, unknown values, and population distributions before performing analytical comparisons.

### 6.1 UCI Diabetes Dataset

Nine categorical columns were assessed.

| Column | Distinct Values |
|---|---:|
| race | 6 |
| gender | 3 |
| age | 10 |
| readmitted | 3 |
| change | 2 |
| diabetesMed | 2 |
| admission_type_id | 8 |
| discharge_disposition_id | 26 |
| admission_source_id | 17 |

#### Readmission Distribution

| Readmission Status | Encounters | Percentage |
|---|---:|---:|
| NO | 54,864 | 53.91% |
| >30 | 35,545 | 34.93% |
| <30 | 11,357 | 11.16% |
| Total | 101,766 | 100% |

#### Key Findings

- The readmission column contained three observed classifications and no missing values.
- Race contained 2,273 question mark placeholders.
- Gender contained three records classified as `Unknown/Invalid`.
- Approximately 46.20% of encounters involved a recorded medication change.
- Approximately 77% of encounters involved prescribed diabetes medication.
- Admission and discharge classification codes require interpretation using the supplied mapping file.

The preliminary early readmission percentage of 11.16% uses all encounters as the denominator. The final KPI will be calculated after establishing eligibility criteria.

### 6.2 SPARCS Dataset

Ten categorical columns were assessed.

| Column | Distinct Values |
|---|---:|
| Health Service Area | 9 |
| Age Group | 5 |
| Gender | 3 |
| Race | 4 |
| Ethnicity | 4 |
| Type of Admission | 6 |
| Patient Disposition | 19 |
| APR Severity of Illness Description | 5 |
| Emergency Department Indicator | 2 |
| Length of Stay | 120 |

Distinct value counts include recognized missing values where applicable.

#### Admission Type Distribution

| Admission Type | Records | Percentage |
|---|---:|---:|
| Emergency | 1,460,204 | 66.47% |
| Elective | 355,896 | 16.20% |
| Newborn | 198,219 | 9.02% |
| Urgent | 168,716 | 7.68% |
| Trauma | 10,050 | 0.46% |
| Not Available | 3,652 | 0.17% |

#### Key Findings

- New York City accounted for 996,124 discharge records, representing 45.35% of the dataset.
- Gender contained 385 records classified as `U`.
- Ethnicity contained 289,643 records classified as `Unknown`.
- Admission type contained 3,652 records classified as `Not Available`.
- Severity of illness contained 456 records classified as `Undetermined`.
- Approximately 62.69% of discharge records had a positive emergency department indicator.
- Length of Stay included the top-coded classification `120+`.

Emergency admission type and emergency department utilization represent different variables and must not be treated as interchangeable.

### 6.3 Proposed Categorical Cleaning Strategy

- Standardize categorical labels where appropriate.
- Preserve meaningful unknown and unavailable classifications.
- Validate categorical values against source documentation.
- Translate UCI classification identifiers using the supplied mapping file.
- Maintain consistent category ordering for age groups and severity levels.
- Preserve original classifications when creating derived analytical categories.
- Include group sizes when reporting comparative performance metrics.

### 6.4 Business Impact

Inconsistent categorical classifications can affect demographic comparisons, readmission analysis, hospital utilization reporting, and resource allocation decisions.

Standardized classifications will improve the consistency of SQL queries, statistical analyses, Excel reports, and Tableau dashboards.

The observed distributions represent preliminary descriptive findings and do not establish causal relationships or differences in performance between patient populations.

## 7. Numerical Data Assessment

Numerical variables were evaluated using minimum values, maximum values, means, medians, standard deviations, missing-value counts, negative-value counts, and zero-value counts.

The purpose of this assessment was to identify potentially invalid values, extreme observations, and distribution characteristics that could affect analytical results.

### 7.1 UCI Diabetes Dataset

| Column | Minimum | Maximum | Mean | Median | Std. Dev. |
|---|---:|---:|---:|---:|---:|
| time_in_hospital | 1 | 14 | 4.40 | 4 | 2.99 |
| num_lab_procedures | 1 | 132 | 43.10 | 44 | 19.67 |
| num_procedures | 0 | 6 | 1.34 | 1 | 1.71 |
| num_medications | 1 | 81 | 16.02 | 15 | 8.13 |
| number_outpatient | 0 | 42 | 0.37 | 0 | 1.27 |
| number_emergency | 0 | 76 | 0.20 | 0 | 0.93 |
| number_inpatient | 0 | 21 | 0.64 | 0 | 1.26 |
| number_diagnoses | 1 | 16 | 7.42 | 8 | 1.93 |

#### Zero-Value Assessment

| Column | Zero-Value Count |
|---|---:|
| num_procedures | 46,652 |
| number_outpatient | 85,027 |
| number_emergency | 90,383 |
| number_inpatient | 67,630 |

#### Key Findings

- No missing or negative values were identified across the eight assessed numerical columns.
- Hospital length of stay ranged from 1 to 14 days.
- The average hospital stay was 4.40 days.
- Previous healthcare utilization variables exhibited characteristics consistent with right-skewed distributions.
- A total of 34,136 encounters had at least one recorded inpatient visit during the preceding year.
- Maximum values of 76 previous emergency visits and 81 medications warrant further investigation but do not automatically represent data errors.
- Zero values in healthcare utilization columns represent recorded counts and should not automatically be classified as missing information.

### 7.2 SPARCS Dataset

Two financial variables were evaluated across the full dataset.

| Metric | Total Charges | Total Costs |
|---|---:|---:|
| Minimum | $0.00 | $0.00 |
| Maximum | $19,694,856.95 | $6,701,232.23 |
| Mean | $90,625.43 | $26,416.58 |
| Median | $47,243.79 | $14,110.45 |
| Standard deviation | $189,402.17 | $55,372.29 |
| Missing values | 0 | 0 |
| Negative values | 0 | 0 |
| Zero values | 2 | 2 |

#### Key Findings

- Both financial columns contained no recognized missing or negative values.
- Each financial column contained two zero-value observations.
- Mean financial values were substantially higher than median values, suggesting right-skewed distributions.
- Extreme financial observations require further investigation before determining their validity.
- Total Charges and Total Costs represent different financial measures and must be analyzed separately.
- Total Costs represents estimated costs rather than hospital revenue or profit.

### 7.3 Proposed Numerical Validation Strategy

During data cleaning and exploratory analysis:

- Validate numerical ranges against source documentation.
- Investigate extreme observations using descriptive statistics and visualizations.
- Examine zero-value financial records.
- Preserve legitimate high-cost and high-utilization observations.
- Convert Birth Weight into a consistent nullable numerical format.
- Convert Length of Stay into a numerical lower-bound representation while preserving top-coded observations.
- Compare numerical distributions before and after cleaning.
- Use both mean and median values when reporting skewed distributions.

### 7.4 Business Impact

Accurate numerical data is essential for evaluating hospital resource utilization, inpatient length of stay, healthcare costs, and patient utilization patterns.

Extreme observations may significantly influence average values and financial performance indicators. Reporting medians alongside averages will provide stakeholders with a more balanced understanding of typical hospital encounters and discharge costs.

No numerical observations were permanently modified or removed during profiling.

## 8. Data Quality Issues and Proposed Resolutions

The data profiling process identified several issues that require further investigation, standardization, or validation before analytical processing and database ingestion.

Issues were prioritized based on their potential impact on analytical accuracy, business reporting, and database integrity.

### 8.1 UCI Diabetes Dataset

| Issue | Priority | Proposed Resolution |
|---|---|---|
| Question mark placeholders | High | Convert placeholders into standardized missing values. |
| Automatic conversion of `None` | High | Preserve the original meaning of laboratory result classifications. |
| Missing diagnosis information | High | Retain records and establish an unknown diagnosis category where appropriate. |
| Readmission eligibility | High | Establish and document eligibility criteria before calculating readmission rates. |
| Encoded admission and discharge classifications | High | Apply the supplied identifier mapping file. |
| Missing demographic information | Medium | Preserve unknown classifications and document their impact on demographic comparisons. |
| High missingness in weight | Medium | Evaluate analytical usefulness before including or excluding the field. |
| Missing medical specialty and payer information | Medium | Retain missing values and document analytical limitations. |
| Extreme healthcare utilization values | Medium | Investigate observations without automatically removing them. |

### 8.2 SPARCS Dataset

| Issue | Priority | Proposed Resolution |
|---|---|---|
| Mixed Birth Weight data types | High | Standardize numerical values and preserve unknown-value indicators. |
| Top-coded Length of Stay | High | Create a numerical lower-bound field and a top-coded indicator. |
| Missing facility identifiers | High | Preserve records and document restrictions on facility-level analysis. |
| No unique discharge identifier | High | Generate a surrogate database primary key without claiming source-record uniqueness. |
| Zero financial values | High | Investigate affected records before determining appropriate treatment. |
| Extreme financial values | High | Validate observations and retain legitimate high-cost records. |
| Financial precision | High | Use appropriate fixed-precision database types. |
| Unknown categorical classifications | Medium | Standardize labels while preserving their original meaning. |
| Missing procedure information | Medium | Determine whether missing information represents unavailable or non-applicable procedures. |
| Missing additional payment information | Medium | Preserve missing values and verify their meaning against source documentation. |

### 8.3 Data Cleaning Principles

The following principles will guide the data cleaning process:

- Preserve original source files.
- Develop separate, reusable cleaning pipelines for each dataset.
- Avoid unnecessary record removal.
- Do not replace missing values with zero without supporting evidence.
- Preserve meaningful unknown and non-applicable classifications.
- Document all transformations and analytical exclusions.
- Maintain separate analytical structures for both datasets.
- Ensure that cleaning procedures are reproducible.

### 8.4 Post-Cleaning Acceptance Criteria

The following validation checks must be completed before database ingestion:

- Reconcile original and processed record counts.
- Confirm UCI encounter identifier uniqueness.
- Confirm identifier completeness where identifiers are required.
- Validate standardized data types.
- Verify expected categorical classifications.
- Validate numerical ranges.
- Confirm that missing-value transformations behave as intended.
- Verify that top-coded length-of-stay records remain identifiable.
- Confirm that financial values retain the required precision.
- Document all removed records and analytical exclusions.
- Generate a post-cleaning validation summary.

### 8.5 Resolution Status

All identified issues are currently documented and pending resolution or further investigation.

Corrective transformations will be implemented during Phase 3, followed by additional integrity validation during database development.

Successful resolution will be determined through documented validation results rather than the completion of cleaning code alone.

## 9. Dataset Limitations

Although both datasets provide valuable information for healthcare operations analysis, several limitations must be considered when interpreting results and developing business recommendations.

### 9.1 UCI Diabetes Dataset Limitations

- The dataset contains historical records from 1999–2008 and may not accurately represent current healthcare practices.
- The population consists of diabetes-related hospital encounters and is not representative of all hospital patients.
- Financial information, including hospital costs and charges, is unavailable.
- Exact admission, discharge, and readmission dates are unavailable.
- Previous healthcare utilization variables represent visits during the preceding year rather than the preceding 30 days.
- Detailed discharge planning and outpatient follow-up information are unavailable.
- Medication change classifications do not provide a complete history of individual medication changes.
- Missing demographic, laboratory, and clinical information may limit certain analytical comparisons.
- Multiple encounters associated with the same patient may affect statistical independence.
- The absence of a recorded readmission does not guarantee that a patient was never readmitted elsewhere.

### 9.2 SPARCS Dataset Limitations

- The dataset represents inpatient discharges within New York State during 2024.
- Unique patient and encounter identifiers are unavailable.
- Individual patients cannot be tracked across multiple hospital encounters.
- Thirty-day readmission rates cannot be calculated directly from the available data.
- Length-of-stay values of 120 days or greater are top-coded, limiting exact calculations.
- Some geographic and facility information is missing or restricted through de-identification.
- Total Costs represents estimated healthcare costs rather than verified actual expenditures.
- Total Charges does not represent actual payments, revenue, or profit.
- Detailed medication histories and outpatient follow-up information are unavailable.
- A single reporting year limits the ability to evaluate year-over-year trends.

### 9.3 Cross-Dataset Limitations

The two datasets represent different patient populations, geographic coverage, reporting periods, and data collection methodologies.

As a result:

- Patient-level and encounter-level joins cannot be performed.
- Financial information from SPARCS cannot be directly assigned to UCI encounters.
- Actual readmission costs cannot be calculated by combining the datasets.
- Historical readmission patterns cannot be assumed to represent current New York State hospital performance.
- Differences in variable definitions must be considered before comparing results.

Both datasets will be analyzed independently to provide complementary perspectives on healthcare operations.

### 9.4 Statistical and Analytical Limitations

This project will primarily use descriptive statistics, exploratory data analysis, and statistical hypothesis testing.

Observed relationships between patient characteristics, healthcare utilization, medication changes, hospital costs, and readmission outcomes do not establish causation.

Potential confounding variables, missing information, population differences, and repeated patient encounters must be considered when interpreting statistical results.

### 9.5 Business Interpretation

Recommendations developed for the XYZ Health and Hospital Network will be based on documented analytical findings and will focus on potential operational improvements.

The findings should support further investigation, resource allocation discussions, and quality improvement initiatives rather than serve as definitive clinical recommendations.

All dashboards, executive reports, and analytical deliverables will communicate relevant dataset limitations to stakeholders.

## 10. Conclusion

The data profiling and quality assessment successfully evaluated 2,298,503 records across two independent healthcare datasets.

The assessment established an understanding of dataset structures, missing information, identifier integrity, categorical distributions, numerical ranges, and data type inconsistencies.

The UCI Diabetes dataset demonstrated strong identifier integrity and provides a foundation for analyzing hospital readmissions, patient characteristics, medication changes, and previous healthcare utilization.

The SPARCS dataset provides a foundation for analyzing hospital costs, charges, inpatient utilization, admission characteristics, and geographic distributions across New York State.

Several data quality concerns were identified, including inconsistent missing-value representations, mixed data types, unknown classifications, top-coded length-of-stay values, and extreme financial observations.

These findings have been documented and prioritized for resolution or further investigation during the data cleaning phase.

Both datasets are suitable for proceeding to data preparation, provided that the proposed transformations and validation requirements are completed before final analytical reporting.

The following objectives will guide the next phase:

- Standardize data types and missing-value representations.
- Develop reusable data cleaning pipelines.
- Create derived analytical variables.
- Establish readmission eligibility criteria.
- Validate data integrity and numerical ranges.
- Reconcile original and processed record counts.
- Prepare both datasets for PostgreSQL ingestion.

All original source files remain unchanged. The profiling process established a baseline against which subsequent data transformations and validation results will be measured.

This assessment provides the foundation for developing reliable, reproducible, and transparent healthcare analytics deliverables for the XYZ Health and Hospital Network project.

## References

- [UCI Diabetes 130-US Hospitals Dataset](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008)
- [New York State SPARCS 2024 Dataset](https://health.data.ny.gov/d/sf4k-39ay)
- Internal profiling script: `src/data_profiling.py`