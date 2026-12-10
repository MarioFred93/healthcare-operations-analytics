# Healthcare Operations Analytics — Data Dictionary

**Author:** Mario Frederick  
**Date:** December 10, 2026  
**Version:** 1.0  
**Project:** XYZ Health and Hospital Network

## 1. Purpose

This data dictionary provides a centralized technical reference for the datasets used in the XYZ Health and Hospital Network Healthcare Operations Analytics project.

The purpose of this document is to:

- Define the meaning and business purpose of each data field.
- Document original and expected data types.
- Identify missing-value representations.
- Establish consistent data transformation standards.
- Support database development and analytical reporting.
- Improve project reproducibility and maintainability.

This document will be updated throughout the project as data transformations, derived variables, database schemas, and validation requirements are implemented.

## 2. Dataset Overview

| Attribute | UCI Diabetes | SPARCS |
|---|---|---|
| Source | UCI Machine Learning Repository | NYS Department of Health |
| Reporting period | 1999–2008 | 2024 |
| Records | 101,766 | 2,196,737 |
| Original columns | 50 | 33 |
| Record granularity | Hospital encounter | Inpatient discharge |
| Primary key | encounter_id | Surrogate key proposed |
| Patient identifier | patient_nbr | Unavailable |
| Primary analytical focus | Readmissions and patient utilization | Hospital costs and operational utilization |

### 2.1 Documentation Standards

Each original data field will be documented using the following attributes:

| Attribute | Definition |
|---|---|
| Column Name | Original source column name |
| Data Type | Expected data type after standardization |
| Description | Meaning and purpose of the field |
| Missing Values | Known missing-value representations |
| Transformation | Proposed cleaning or standardization requirements |

### 2.2 Dataset Independence

Both datasets will maintain independent data structures, cleaning pipelines, and analytical models.

The datasets cannot be joined at the patient or encounter level because they represent different populations and do not share compatible record identifiers.

### 2.3 Document Status

This version represents the pre-cleaning data dictionary. Proposed data types and transformations remain subject to validation during data preparation and database development.

Source field definitions, classification mappings, and proposed
transformation rules require final verification against official
dataset documentation before implementation.

## 3. UCI Diabetes Data Dictionary

### 3.1 Patient and Encounter Identifiers

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| encounter_id | BIGINT | Unique identifier assigned to each hospital encounter. | None observed | Preserve original values and establish as the encounter table primary key. |
| patient_nbr | BIGINT | Identifier assigned to an individual patient across recorded hospital encounters. | None observed | Preserve original values and establish patient table primary key and encounter table foreign key. |

#### Data Integrity Requirements

- Encounter identifiers must be unique and non-null.
- Patient identifiers must be non-null.
- Repeated patient identifiers are permitted within the encounter table.
- Patient identifiers must be unique within the patient table.
- Every encounter must reference a valid patient record.

#### Profiling Results

| Metric | Result |
|---|---:|
| Unique encounters | 101,766 |
| Unique patients | 71,518 |
| Patients with multiple encounters | 16,773 |
| Duplicate encounter identifiers | 0 |
| Missing identifiers | 0 |

#### Database Relationship

The patient and encounter tables will maintain a one-to-many relationship. A single patient may have multiple hospital encounters, while each encounter is associated with one patient.

### 3.2 Patient Demographics

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| race | VARCHAR | Recorded patient racial classification. | `?` | Standardize missing values and preserve original classifications. |
| gender | VARCHAR | Recorded patient gender classification. | `Unknown/Invalid` | Preserve unknown classifications and standardize labels where appropriate. |
| age | VARCHAR | Patient age represented in ten-year intervals. | None observed | Preserve original age ranges and establish logical category ordering. |
| weight | VARCHAR | Patient weight represented in kilogram intervals. | `?` | Standardize missing values and preserve original weight ranges. |

#### Data Quality Findings

| Column | Missing or Unknown Records | Percentage |
|---|---:|---:|
| race | 2,273 | 2.23% |
| gender | 3 | Less than 0.01% |
| age | 0 | 0.00% |
| weight | 98,569 | 96.86% |

#### Proposed Validation Requirements

- Validate demographic classifications against source documentation.
- Preserve meaningful unknown classifications.
- Ensure age groups follow a consistent numerical ordering.
- Avoid assigning estimated ages or weights without supporting evidence.
- Evaluate the analytical usefulness of weight due to its high missingness.
- Preserve encounter-level demographic information.

#### Business Applications

These variables will support:

- Readmission rate comparisons across demographic groups.
- Identification of populations with higher healthcare utilization.
- Length-of-stay comparisons across age groups.
- Assessment of potential differences in healthcare outcomes.

Demographic comparisons must include appropriate denominators,
population sizes, and relevant data limitations.

### 3.3 Admission and Discharge Information

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| admission_type_id | SMALLINT | Coded classification identifying the type of hospital admission. | No nulls observed; unknown classifications may exist. | Preserve original identifier and map to admission type descriptions. |
| discharge_disposition_id | SMALLINT | Coded classification identifying the patient's disposition following discharge. | No nulls observed; unknown classifications may exist. | Preserve original identifier and map to discharge disposition descriptions. |
| admission_source_id | SMALLINT | Coded classification identifying the source from which the patient was admitted. | No nulls observed; unknown classifications may exist. | Preserve original identifier and map to admission source descriptions. |
| payer_code | VARCHAR | Coded classification identifying the recorded payment or insurance category. | `?` | Standardize missing values and preserve original payer classifications. |
| medical_specialty | VARCHAR | Recorded medical specialty of the admitting physician. | `?` | Standardize missing values and preserve specialty classifications. |

#### Data Quality Findings

| Column | Finding |
|---|---|
| admission_type_id | 8 distinct identifiers |
| discharge_disposition_id | 26 distinct identifiers |
| admission_source_id | 17 distinct identifiers |
| payer_code | 40,256 missing values (39.56%) |
| medical_specialty | 49,949 missing values (49.08%) |

#### Proposed Validation Requirements

- Validate admission and discharge identifiers against the supplied IDS_mapping.csv file.
- Identify codes representing unknown, unavailable, or unmapped classifications.
- Preserve original identifiers when assigning descriptive labels.
- Establish readmission eligibility criteria using discharge disposition classifications.
- Evaluate missing payer and medical specialty information before conducting group-level comparisons.
- Validate relationships between encounter records and classification lookup tables.

#### Business Applications

These variables will support:

- Hospital utilization analysis by admission type.
- Length-of-stay comparisons by admission classification.
- Readmission analysis by discharge disposition.
- Identification of potential discharge planning opportunities.
- Healthcare utilization comparisons by medical specialty.
- Analysis of patient payment and insurance classifications.

Discharge disposition classifications will be particularly important when determining which encounters are eligible for readmission analysis.

### 3.4 Healthcare Utilization

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| time_in_hospital | SMALLINT | Number of days spent in the hospital during the encounter. | None observed | Preserve numerical values and validate acceptable ranges. |
| num_lab_procedures | SMALLINT | Number of laboratory procedures performed during the encounter. | None observed | Preserve numerical values and validate non-negative counts. |
| num_procedures | SMALLINT | Number of procedures performed during the encounter, excluding laboratory procedures. | None observed | Preserve numerical values, including legitimate zeros. |
| number_outpatient | SMALLINT | Number of outpatient visits during the year preceding the encounter. | None observed | Preserve original counts and use in derived utilization metrics. |
| number_emergency | SMALLINT | Number of emergency visits during the year preceding the encounter. | None observed | Preserve original counts and investigate extreme observations. |
| number_inpatient | SMALLINT | Number of inpatient visits during the year preceding the encounter. | None observed | Preserve original counts and create utilization categories where appropriate. |

#### Data Quality Findings

| Column | Minimum | Maximum | Mean | Median |
|---|---:|---:|---:|---:|
| time_in_hospital | 1 | 14 | 4.40 | 4 |
| num_lab_procedures | 1 | 132 | 43.10 | 44 |
| num_procedures | 0 | 6 | 1.34 | 1 |
| number_outpatient | 0 | 42 | 0.37 | 0 |
| number_emergency | 0 | 76 | 0.20 | 0 |
| number_inpatient | 0 | 21 | 0.64 | 0 |

No missing or negative values were identified across these six columns.

#### Proposed Validation Requirements

- Confirm that all utilization counts contain valid integers.
- Validate hospital length-of-stay ranges.
- Preserve legitimate zero-value observations.
- Investigate unusually high utilization counts.
- Compare numerical distributions before and after cleaning.
- Verify that derived utilization metrics reconcile with their original components.

#### Proposed Derived Variables

| Variable | Description |
|---|---|
| total_prior_visits | Sum of previous outpatient, emergency, and inpatient visit counts. |
| prior_inpatient_utilization_group | Classification based on the number of previous inpatient visits. |
| length_of_stay_group | Classification based on the duration of the current hospital encounter. |

#### Business Applications

These variables will support:

- Average and median hospital length-of-stay calculations.
- Total inpatient days and resource utilization analysis.
- Identification of populations with frequent healthcare utilization.
- Readmission comparisons based on previous inpatient visits.
- Assessment of laboratory and procedural utilization.
- Identification of potential opportunities for enhanced discharge planning and outpatient follow-up.

Previous healthcare utilization counts represent visits during the preceding year, not the preceding 30 days. Associations between previous utilization and readmission outcomes must be evaluated before developing business recommendations.

### 3.5 Clinical and Diagnostic Information

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| diag_1 | VARCHAR | Primary diagnosis associated with the hospital encounter, represented by an ICD-9 code. | `?` | Preserve original diagnosis code and create a standardized diagnosis category. |
| diag_2 | VARCHAR | Secondary diagnosis associated with the hospital encounter. | `?` | Preserve original diagnosis code and standardize missing values. |
| diag_3 | VARCHAR | Additional secondary diagnosis associated with the hospital encounter. | `?` | Preserve original diagnosis code and standardize missing values. |
| number_diagnoses | SMALLINT | Number of diagnoses recorded for the encounter. | None observed | Preserve numerical values and validate acceptable ranges. |
| max_glu_serum | VARCHAR | Recorded glucose serum test result classification. | `None` | Preserve original laboratory result classifications and distinguish unperformed tests from missing information. |
| A1Cresult | VARCHAR | Recorded hemoglobin A1C test result classification. | `None` | Preserve original laboratory result classifications and distinguish unperformed tests from missing information. |

#### Data Quality Findings

| Column | Missing or Unrecorded Results | Percentage |
|---|---:|---:|
| diag_1 | 21 | 0.02% |
| diag_2 | 358 | 0.35% |
| diag_3 | 1,423 | 1.40% |
| number_diagnoses | 0 | 0.00% |
| max_glu_serum | 96,420 | 94.75% |
| A1Cresult | 84,748 | 83.28% |

The number_diagnoses column contains values ranging from 1 to 16, with an average of 7.42 diagnoses per encounter.

#### Laboratory Result Classifications

| Column | Observed Classifications |
|---|---|
| max_glu_serum | None, Norm, >200, >300 |
| A1Cresult | None, Norm, >7, >8 |

The literal classification `None` was automatically converted into a missing value during initial Pandas ingestion. Its original meaning must be preserved during data cleaning.

#### Proposed Validation Requirements

- Preserve ICD-9 diagnosis codes as strings.
- Validate diagnosis code formats.
- Preserve alphabetical diagnosis codes and decimal points.
- Standardize missing diagnosis information.
- Establish documented diagnosis grouping rules.
- Validate the number of recorded diagnoses.
- Preserve original laboratory result classifications.
- Verify laboratory result definitions against source documentation.

#### Proposed Derived Variables

| Variable | Description |
|---|---|
| primary_diagnosis_category | Standardized clinical category derived from the primary diagnosis code. |
| glucose_test_recorded | Indicator identifying whether a glucose test result was recorded. |
| a1c_test_recorded | Indicator identifying whether an A1C test result was recorded. |

#### Business Applications

These variables will support:

- Readmission comparisons across diagnosis categories.
- Average length-of-stay analysis by primary diagnosis.
- Identification of diagnosis categories associated with higher inpatient utilization.
- Analysis of recorded laboratory testing patterns.
- Assessment of relationships between recorded clinical characteristics and readmission outcomes.

Missing or unrecorded laboratory results must not be interpreted as normal test results. Clinical classifications will support exploratory operational analysis rather than individual patient treatment recommendations.

### 3.6 Medication Information

Medication variables describe medications administered or prescribed during hospital encounters, recorded dosage classifications, and changes in diabetes medication treatment.

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| num_medications | SMALLINT | Number of distinct medications administered during the encounter. | None observed | Preserve numerical counts and validate ranges. |
| metformin | VARCHAR | Recorded metformin medication status. | None observed | Standardize medication classifications. |
| repaglinide | VARCHAR | Recorded repaglinide medication status. | None observed | Standardize medication classifications. |
| nateglinide | VARCHAR | Recorded nateglinide medication status. | None observed | Standardize medication classifications. |
| chlorpropamide | VARCHAR | Recorded chlorpropamide medication status. | None observed | Standardize medication classifications. |
| glimepiride | VARCHAR | Recorded glimepiride medication status. | None observed | Standardize medication classifications. |
| acetohexamide | VARCHAR | Recorded acetohexamide medication status. | None observed | Standardize medication classifications. |
| glipizide | VARCHAR | Recorded glipizide medication status. | None observed | Standardize medication classifications. |
| glyburide | VARCHAR | Recorded glyburide medication status. | None observed | Standardize medication classifications. |
| tolbutamide | VARCHAR | Recorded tolbutamide medication status. | None observed | Standardize medication classifications. |
| pioglitazone | VARCHAR | Recorded pioglitazone medication status. | None observed | Standardize medication classifications. |
| rosiglitazone | VARCHAR | Recorded rosiglitazone medication status. | None observed | Standardize medication classifications. |
| acarbose | VARCHAR | Recorded acarbose medication status. | None observed | Standardize medication classifications. |
| miglitol | VARCHAR | Recorded miglitol medication status. | None observed | Standardize medication classifications. |
| troglitazone | VARCHAR | Recorded troglitazone medication status. | None observed | Standardize medication classifications. |
| tolazamide | VARCHAR | Recorded tolazamide medication status. | None observed | Standardize medication classifications. |
| examide | VARCHAR | Recorded examide medication status. | None observed | Standardize medication classifications. |
| citoglipton | VARCHAR | Recorded citoglipton medication status. | None observed | Standardize medication classifications. |
| insulin | VARCHAR | Recorded insulin medication status. | None observed | Standardize medication classifications. |
| glyburide-metformin | VARCHAR | Recorded combination medication status. | None observed | Standardize medication classifications. |
| glipizide-metformin | VARCHAR | Recorded combination medication status. | None observed | Standardize medication classifications. |
| glimepiride-pioglitazone | VARCHAR | Recorded combination medication status. | None observed | Standardize medication classifications. |
| metformin-rosiglitazone | VARCHAR | Recorded combination medication status. | None observed | Standardize medication classifications. |
| metformin-pioglitazone | VARCHAR | Recorded combination medication status. | None observed | Standardize medication classifications. |
| change | VARCHAR | Indicates whether a change in diabetes medication was recorded during the encounter. | None observed | Preserve original classification and create a Boolean indicator. |
| diabetesMed | VARCHAR | Indicates whether diabetes medication was prescribed. | None observed | Preserve original classification and create a Boolean indicator. |

#### Medication Status Classifications

| Classification | Description |
|---|---|
| No | Medication was not prescribed. |
| Steady | Medication dosage remained unchanged. |
| Up | Medication dosage increased. |
| Down | Medication dosage decreased. |

Not every medication column necessarily contains all four classifications.

#### Medication Change Classifications

| Column | Value | Description |
|---|---|---|
| change | Ch | A diabetes medication change was recorded. |
| change | No | No diabetes medication change was recorded. |
| diabetesMed | Yes | Diabetes medication was prescribed. |
| diabetesMed | No | Diabetes medication was not prescribed. |

#### Data Quality Findings

| Metric | Result |
|---|---:|
| Minimum number of medications | 1 |
| Maximum number of medications | 81 |
| Average number of medications | 16.02 |
| Median number of medications | 15 |
| Encounters with medication changes | 47,011 |
| Encounters without medication changes | 54,755 |
| Encounters with prescribed diabetes medication | 78,363 |
| Encounters without prescribed diabetes medication | 23,403 |

#### Proposed Validation Requirements

- Validate medication status classifications across all 23 medication-specific columns.
- Preserve the distinction between medication absence and missing information.
- Identify medication columns containing constant values.
- Validate medication counts and investigate extreme observations.
- Preserve original medication classifications when creating derived indicators.
- Document any medication columns excluded from analytical reporting.

#### Business Applications

Medication variables will support analysis of relationships between medication changes, medication utilization, clinical complexity, and hospital readmission outcomes.

The number of medication fields classified as `Up` or `Down` will represent the number of medication fields with recorded dosage changes, not the total number of individual medication change events.

Medication information will be used for exploratory operational analysis and will not be used to recommend individual patient treatments.

### 3.7 Readmission Outcomes

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| readmitted | VARCHAR | Recorded hospital readmission outcome following the encounter. | None observed | Preserve original classifications and create an early readmission indicator. |

#### Readmission Classifications

| Classification | Description | Encounters |
|---|---|---:|
| NO | No subsequent readmission recorded. | 54,864 |
| >30 | Readmission recorded in the later readmission category. | 35,545 |
| <30 | Readmission recorded within the source-defined early readmission category. | 11,357 |
| Total | All recorded encounters. | 101,766 |

The original source classifications will be retained. The precise treatment of the 30-day boundary will follow the official dataset definition.

#### Proposed Readmission Indicators

| Variable | Expected Data Type | Description |
|---|---|---|
| early_readmission_flag | BOOLEAN | Indicates whether the original readmission classification is `<30`. |
| readmission_eligible | BOOLEAN | Indicates whether an encounter meets documented readmission eligibility criteria. |

#### Proposed Validation Requirements

- Confirm that all readmission values match expected classifications.
- Preserve original readmission outcomes.
- Establish eligibility criteria using verified discharge disposition mappings.
- Document excluded encounters and exclusion reasons.
- Validate readmission indicator calculations.
- Reconcile readmission counts before and after cleaning.

#### Business Applications

The readmission outcome will serve as the primary outcome variable for the UCI analytical dataset.

Readmission analysis will examine relationships involving:

- Patient demographics.
- Previous healthcare utilization.
- Medication changes.
- Primary diagnosis categories.
- Hospital length of stay.
- Admission and discharge classifications.

The preliminary early readmission percentage is 11.16% across all recorded encounters. The final readmission KPI will use the documented eligible encounter population.

## 4. SPARCS Data Dictionary

The New York State SPARCS dataset contains 33 original columns representing inpatient hospital discharges during 2024.

The dataset will support financial analysis, geographic comparisons, hospital resource utilization, admission patterns, and clinical complexity assessments.

### 4.1 Geographic and Facility Information

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| Health Service Area | VARCHAR | Regional health service area associated with the hospital. | NULL | Preserve regional classifications and standardize missing values. |
| Hospital County | VARCHAR | New York State county associated with the hospital. | NULL | Preserve county classifications. |
| Operating Certificate Number | VARCHAR | Identifier associated with the facility's operating certificate. | NULL | Preserve identifier formatting and remove unintended decimal representations. |
| Permanent Facility Id | VARCHAR | Identifier assigned to the healthcare facility. | NULL | Preserve identifier formatting and validate facility relationships. |
| Facility Name | VARCHAR | Recorded name of the healthcare facility. | No nulls observed; suppressed values may exist. | Preserve facility names and identify de-identified classifications. |
| Zip Code | VARCHAR | Three-digit ZIP code classification associated with the patient's residence. | NULL | Preserve formatting, leading zeros, and suppression classifications. |

#### Data Quality Findings

| Column | Null Count | Percentage |
|---|---:|---:|
| Health Service Area | 5,295 | 0.24% |
| Hospital County | 5,295 | 0.24% |
| Operating Certificate Number | 5,295 | 0.24% |
| Permanent Facility Id | 5,295 | 0.24% |
| Facility Name | 0 | 0.00% |
| Zip Code | 41,972 | 1.91% |

#### Proposed Validation Requirements

- Preserve facility identifiers without treating them as numerical measurements.
- Validate facility identifier and facility name relationships.
- Identify suppressed or de-identified geographic information.
- Preserve records with unavailable facility information.
- Validate regional classifications before geographic aggregation.
- Verify facility identifiers before attributing records to specific hospital networks.

#### Business Applications

These variables will support geographic comparisons, facility-level reporting, regional cost analysis, and identification of differences in hospital utilization across New York State.

### 4.2 Patient Demographics

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| Age Group | VARCHAR | Patient age represented by a predefined age category. | None observed | Preserve original age groups and establish logical ordering. |
| Gender | VARCHAR | Recorded patient gender classification. | `U` | Preserve unknown classifications and standardize labels. |
| Race | VARCHAR | Recorded patient racial classification. | No nulls observed | Preserve original classifications. |
| Ethnicity | VARCHAR | Recorded patient ethnicity classification. | `Unknown` | Preserve unknown classifications. |
| Birth Weight | INTEGER | Recorded newborn birth weight in grams, where applicable. | NULL, `UNKN` | Convert valid numerical values into a nullable integer and preserve unknown-value indicators. |

#### Age Group Classifications

| Classification | Description |
|---|---|
| 0 to 17 | Patients aged 0–17 years. |
| 18 to 29 | Patients aged 18–29 years. |
| 30 to 49 | Patients aged 30–49 years. |
| 50 to 69 | Patients aged 50–69 years. |
| 70 or Older | Patients aged 70 years or older. |

#### Data Quality Findings

| Issue | Record Count |
|---|---:|
| Unknown gender classifications | 385 |
| Unknown ethnicity classifications | 289,643 |
| Existing missing birth weights | 1,988,915 |
| Explicit unknown birth weights | 122 |
| Convertible numerical birth weights | 207,700 |

#### Proposed Validation Requirements

- Validate demographic classifications against source documentation.
- Preserve meaningful unknown classifications.
- Validate birth weight numerical conversions and acceptable ranges.
- Investigate the applicability of birth weight to individual discharge categories.
- Avoid imputing demographic information without supporting evidence.
- Preserve the original demographic categories.

#### Business Applications

Demographic variables will support hospital cost comparisons, length-of-stay analysis, discharge volume reporting, and resource utilization comparisons across patient populations.

### 4.3 Admission and Discharge Information

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| Length of Stay | VARCHAR | Number of inpatient days associated with the discharge, including top-coded values. | None observed | Preserve original value and create a numerical lower-bound field. |
| Type of Admission | VARCHAR | Classification describing the circumstances of hospital admission. | `Not Available` | Preserve original classifications and create analytical indicators. |
| Patient Disposition | VARCHAR | Recorded patient status or destination following discharge. | None observed | Preserve original classifications and create broader categories where appropriate. |
| Discharge Year | SMALLINT | Calendar year in which the patient was discharged. | None observed | Validate reporting year. |
| Emergency Department Indicator | VARCHAR | Indicates whether emergency department services were associated with the inpatient discharge. | None observed | Preserve original classification and create a Boolean indicator. |

#### Admission Type Classifications

| Classification | Records |
|---|---:|
| Emergency | 1,460,204 |
| Elective | 355,896 |
| Newborn | 198,219 |
| Urgent | 168,716 |
| Trauma | 10,050 |
| Not Available | 3,652 |

#### Emergency Department Classifications

| Classification | Records | Percentage |
|---|---:|---:|
| Y | 1,377,141 | 62.69% |
| N | 819,596 | 37.31% |

#### Length-of-Stay Considerations

The Length of Stay column includes the top-coded classification `120+`.

These observations represent inpatient stays of at least 120 days. The exact length of stay is unavailable.

A numerical lower-bound value of 120 will be assigned to these observations while retaining an indicator identifying top-coded records.

Aggregations using these values will be documented as lower-bound estimates where applicable.

#### Proposed Validation Requirements

- Validate expected admission classifications.
- Confirm that all discharge years match the reporting period.
- Validate emergency department indicator classifications.
- Preserve all top-coded length-of-stay observations.
- Validate numerical length-of-stay conversions.
- Distinguish emergency admission type from emergency department utilization.

#### Business Applications

These variables will support admission volume analysis, inpatient utilization reporting, discharge disposition comparisons, emergency department utilization, and length-of-stay analysis.

### 4.4 Clinical and Diagnostic Information

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| CCSR Diagnosis Code | VARCHAR | Clinical Classifications Software Refined diagnosis category code. | None observed | Preserve original code and validate category relationships. |
| CCSR Diagnosis Description | VARCHAR | Description associated with the CCSR diagnosis category. | None observed | Preserve descriptive classification. |
| CCSR Procedure Code | VARCHAR | Clinical Classifications Software Refined procedure category code. | NULL | Preserve original code and standardize missing values. |
| CCSR Procedure Description | VARCHAR | Description associated with the CCSR procedure category. | NULL | Preserve descriptions and validate code relationships. |
| APR DRG Code | VARCHAR | All Patient Refined Diagnosis Related Group code. | None observed | Preserve classification code. |
| APR DRG Description | VARCHAR | Description associated with the APR diagnosis-related group. | None observed | Preserve descriptive classification. |
| APR MDC Code | VARCHAR | Major Diagnostic Category code associated with the APR classification. | None observed | Preserve classification code. |
| APR MDC Description | VARCHAR | Description associated with the major diagnostic category. | None observed | Preserve descriptive classification. |
| APR Severity of Illness Code | SMALLINT | Coded classification representing severity of illness. | None observed | Preserve original severity code and validate mappings. |
| APR Severity of Illness Description | VARCHAR | Descriptive classification representing severity of illness. | `Undetermined` | Preserve original classifications and establish logical ordering. |
| APR Risk of Mortality | VARCHAR | Classification representing the estimated risk of mortality associated with the discharge. | No nulls observed | Preserve classifications and establish logical ordering. |
| APR Medical Surgical Description | VARCHAR | Classification identifying the medical or surgical nature of the APR diagnosis-related group. | None observed | Preserve original classifications. |

#### Data Quality Findings

| Column | Missing Records | Percentage |
|---|---:|---:|
| CCSR Procedure Code | 643,764 | 29.31% |
| CCSR Procedure Description | 643,764 | 29.31% |

Missing procedure information will be investigated to determine whether it represents unavailable information or the absence of an applicable procedure classification.

#### Severity of Illness Distribution

| Classification | Records | Percentage |
|---|---:|---:|
| Minor | 619,207 | 28.19% |
| Moderate | 820,465 | 37.35% |
| Major | 573,480 | 26.11% |
| Extreme | 183,129 | 8.34% |
| Undetermined | 456 | 0.02% |

Percentages may not total exactly 100% because of rounding.

#### Proposed Validation Requirements

- Validate clinical classification codes against source documentation.
- Verify relationships between classification codes and descriptions.
- Preserve unknown and undetermined classifications.
- Investigate missing procedure information.
- Validate severity classification mappings.
- Avoid treating ordinal severity classifications as continuous numerical measurements.

#### Business Applications

Clinical and diagnostic variables will support:

- Hospital cost analysis by diagnosis category.
- Length-of-stay comparisons by clinical complexity.
- Identification of diagnosis groups consuming substantial inpatient resources.
- Financial comparisons across severity classifications.
- Medical and surgical utilization analysis.

Risk-of-mortality classifications represent assigned risk categories rather than observed patient mortality outcomes.

### 4.5 Payment Information

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| Payment Typology 1 | VARCHAR | Primary recorded payment source classification. | NULL | Preserve original payment classifications. |
| Payment Typology 2 | VARCHAR | Secondary recorded payment source classification. | NULL | Preserve missing values and original classifications. |
| Payment Typology 3 | VARCHAR | Tertiary recorded payment source classification. | NULL | Preserve missing values and original classifications. |

#### Data Quality Findings

| Column | Missing Records | Percentage |
|---|---:|---:|
| Payment Typology 1 | 227 | 0.01% |
| Payment Typology 2 | 1,204,408 | 54.83% |
| Payment Typology 3 | 1,956,699 | 89.07% |

Missing secondary and tertiary payment classifications may represent the absence of additional payment sources rather than incomplete reporting. This interpretation requires confirmation.

#### Proposed Validation Requirements

- Validate payment classifications against source documentation.
- Preserve the distinction between primary and additional payment sources.
- Avoid replacing missing payment classifications with unsupported values.
- Document payment classification exclusions where applicable.

#### Business Applications

Payment information will support discharge volume, hospital cost, and resource utilization comparisons across recorded payment classifications.

Payment classifications do not provide actual reimbursement amounts and cannot independently establish hospital revenue or profitability.

### 4.6 Financial Information

| Column Name | Expected Data Type | Description | Missing Values | Proposed Transformation |
|---|---|---|---|---|
| Total Charges | NUMERIC(15,2) | Total reported hospital charges associated with the inpatient discharge. | None observed | Preserve financial precision and validate numerical ranges. |
| Total Costs | NUMERIC(15,2) | Estimated hospital costs associated with the inpatient discharge. | None observed | Preserve financial precision and validate numerical ranges. |

#### Financial Profiling Results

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

#### Proposed Validation Requirements

- Preserve financial precision during ingestion and database storage.
- Validate non-negative financial values.
- Investigate zero-cost and zero-charge observations.
- Investigate extreme financial observations.
- Preserve legitimate high-cost discharge records.
- Reconcile financial totals before and after database ingestion.
- Distinguish hospital charges from estimated hospital costs.

#### Business Applications

Financial variables will support:

- Total estimated inpatient costs.
- Average and median estimated costs per discharge.
- Total hospital charges.
- Average costs by diagnosis category.
- Cost comparisons by severity of illness.
- Geographic and facility-level financial comparisons.
- Identification of high-resource-utilization clinical categories.

Hospital charges must not be interpreted as actual payments or revenue. Differences between charges and estimated costs must not be interpreted as hospital profit.

## 5. Derived Analytical Variables

Derived variables will be created during data cleaning and analytical preparation to support consistent KPI calculations, SQL queries, statistical analysis, and dashboard reporting.

All derived variables will maintain traceability to their original source columns.

### 5.1 UCI Diabetes Derived Variables

| Variable Name | Expected Data Type | Source Columns | Proposed Definition |
|---|---|---|---|
| early_readmission_flag | BOOLEAN | readmitted | True when the original classification is `<30`. |
| readmission_eligible | BOOLEAN | discharge_disposition_id, readmitted | Indicates whether an encounter meets documented readmission eligibility criteria. |
| total_prior_visits | INTEGER | number_outpatient, number_emergency, number_inpatient | Sum of the three previous healthcare utilization counts. |
| prior_inpatient_utilization_group | VARCHAR | number_inpatient | Proposed categories: 0, 1, 2, and 3 or more previous inpatient visits. |
| length_of_stay_group | VARCHAR | time_in_hospital | Proposed categories: 1–3 days, 4–7 days, and 8–14 days. |
| primary_diagnosis_category | VARCHAR | diag_1 | Broader clinical classification derived from the primary ICD-9 diagnosis code. |
| medication_change_flag | BOOLEAN | change | True when the original classification is `Ch`. |
| diabetes_medication_flag | BOOLEAN | diabetesMed | True when the original classification is `Yes`. |
| medication_dosage_change_count | SMALLINT | 23 medication-specific columns | Count of medication fields classified as `Up` or `Down`. |
| glucose_test_recorded | BOOLEAN | max_glu_serum | Indicates whether a glucose test result was recorded. |
| a1c_test_recorded | BOOLEAN | A1Cresult | Indicates whether an A1C test result was recorded. |
| patient_encounter_count | INTEGER | patient_nbr, encounter_id | Number of recorded encounters associated with each patient. |
| repeat_patient_flag | BOOLEAN | patient_encounter_count | True when a patient has more than one recorded encounter. |

Patient-level encounter counts may be calculated through SQL views or aggregated analytical tables rather than permanently stored in the encounter table.

### 5.2 SPARCS Derived Variables

| Variable Name | Expected Data Type | Source Columns | Proposed Definition |
|---|---|---|---|
| discharge_id | BIGINT | System generated | Surrogate identifier assigned to each database discharge record. |
| length_of_stay_days | SMALLINT | Length of Stay | Numerical lower-bound representation of inpatient days. |
| length_of_stay_topcoded_flag | BOOLEAN | Length of Stay | True when the original value is `120+`. |
| length_of_stay_group | VARCHAR | length_of_stay_days, length_of_stay_topcoded_flag | Categorized inpatient length of stay using documented boundaries. |
| emergency_admission_flag | BOOLEAN | Type of Admission | True for Emergency admissions, false for other known classifications, and null when unavailable. |
| emergency_department_flag | BOOLEAN | Emergency Department Indicator | True when the original classification is `Y`. |
| high_severity_flag | BOOLEAN | APR Severity of Illness Description | True for Major or Extreme severity, false for Minor or Moderate, and null when undetermined. |
| nyc_region_flag | BOOLEAN | Health Service Area | True for New York City, false for other known regions, and null when unavailable. |
| birth_weight_unknown_flag | BOOLEAN | Birth Weight | True when the original classification is `UNKN`. |
| facility_information_missing_flag | BOOLEAN | Permanent Facility Id, Facility Name | Indicates whether required facility identification information is missing or suppressed. |
| zero_cost_flag | BOOLEAN | Total Costs | True when the reported estimated cost equals zero. |
| zero_charge_flag | BOOLEAN | Total Charges | True when reported hospital charges equal zero. |

### 5.3 Key Performance Indicator Definitions

| KPI | Dataset | Calculation |
|---|---|---|
| Total encounters | UCI | Count of distinct encounter identifiers. |
| Unique patients | UCI | Count of distinct patient identifiers. |
| Early readmission rate | UCI | Eligible encounters classified as early readmissions divided by all eligible encounters with known outcomes, multiplied by 100. |
| Average length of stay | UCI | Total inpatient days divided by encounter count. |
| Median length of stay | UCI | Median recorded inpatient days. |
| Total inpatient days | UCI | Sum of time_in_hospital. |
| Repeat patient rate | UCI | Patients with multiple encounters divided by unique patients, multiplied by 100. |
| Additional patient encounters | UCI | Total encounters minus unique patients. |
| Average procedures | UCI | Average num_procedures per encounter. |
| Medication change rate | UCI | Encounters with recorded medication changes divided by encounters with known medication change status, multiplied by 100. |
| Total discharges | SPARCS | Count of discharge records. |
| Total estimated costs | SPARCS | Sum of Total Costs. |
| Average estimated cost | SPARCS | Total estimated costs divided by discharge count with valid cost information. |
| Median estimated cost | SPARCS | Median valid Total Costs value. |
| Total hospital charges | SPARCS | Sum of Total Charges. |
| Emergency admission rate | SPARCS | Emergency admissions divided by discharges with known admission classifications, multiplied by 100. |
| Emergency department utilization rate | SPARCS | Discharges with a positive emergency department indicator divided by discharges with known indicator status, multiplied by 100. |
| High severity rate | SPARCS | Major and Extreme severity discharges divided by discharges with determined severity, multiplied by 100. |
| Average length-of-stay lower bound | SPARCS | Average numerical length-of-stay lower-bound value. |
| Total inpatient days lower bound | SPARCS | Sum of numerical length-of-stay lower-bound values. |

### 5.4 Derived Variable Validation

All derived variables must satisfy the following requirements:

- Maintain documented relationships with source columns.
- Produce consistent results across repeated executions.
- Preserve original source information.
- Handle missing and unknown values appropriately.
- Avoid unsupported assumptions.
- Reconcile calculated indicators with original classifications.
- Produce consistent KPI results across Python, PostgreSQL, Excel, and Tableau when equivalent filters and eligibility rules are applied.

Derived variable definitions and category boundaries remain provisional until implementation and validation are completed.

## 6. Data Type and Missing-Value Standards

### 6.1 Database Data Type Standards

| Data Type | Intended Use |
|---|---|
| BIGINT | Patient identifiers, encounter identifiers, and generated discharge identifiers. |
| INTEGER | Aggregated counts and numerical measurements requiring larger storage ranges. |
| SMALLINT | Small numerical counts, reporting years, and selected classification codes. |
| VARCHAR | Categorical classifications, descriptions, and formatted identifiers. |
| BOOLEAN | Derived true-or-false analytical indicators. |
| NUMERIC(15,2) | Financial values requiring fixed decimal precision. |

Final database data types and constraints will be validated during PostgreSQL schema development.

### 6.2 Missing-Value Standards

| Original Representation | Intended Treatment |
|---|---|
| NULL or NaN | Preserve as missing information where appropriate. |
| ? | Convert to a standardized null representation in applicable UCI columns. |
| None | Preserve meaningful laboratory result classifications in UCI. |
| UNKN | Convert to a nullable numerical value while preserving an explicit unknown indicator for Birth Weight. |
| Unknown/Invalid | Preserve meaningful unknown demographic classification. |
| Unknown | Preserve explicit unknown classification. |
| U | Preserve or standardize unknown gender classification. |
| Not Available | Preserve unavailable classification. |
| Undetermined | Preserve undetermined severity classification. |
| 0 | Preserve legitimate numerical zero values. |
| No | Preserve meaningful negative medication classifications. |
| NO | Preserve original no-recorded-readmission classification. |
| 120+ | Preserve original top-coded length-of-stay classification and create a numerical lower-bound representation. |

Missing-value transformations will be applied according to individual column definitions rather than through indiscriminate replacement across entire datasets.

### 6.3 Column Naming Standards

Processed datasets and PostgreSQL database structures will use consistent snake_case naming conventions.

Examples:

| Original Column | Proposed Standardized Column |
|---|---|
| A1Cresult | a1c_result |
| diabetesMed | diabetes_med |
| glyburide-metformin | glyburide_metformin |
| Health Service Area | health_service_area |
| Permanent Facility Id | permanent_facility_id |
| Zip Code | zip_code |
| Length of Stay | length_of_stay |
| APR Severity of Illness Description | apr_severity_of_illness_description |
| Total Charges | total_charges |
| Total Costs | total_costs |

Original source column names will remain documented to maintain transformation traceability.

### 6.4 Data Integrity Standards

The following integrity requirements will guide data preparation and database development:

- Preserve original raw datasets.
- Maintain unique UCI encounter identifiers.
- Maintain unique patient identifiers within the patient table.
- Validate patient-to-encounter foreign key relationships.
- Generate unique surrogate identifiers for SPARCS discharge records.
- Preserve legitimate repeated SPARCS observations.
- Validate numerical ranges and categorical classifications.
- Preserve financial precision.
- Document analytical exclusions and eligibility criteria.
- Reconcile record counts and financial totals throughout the data pipeline.

### 6.5 Data Transformation Standards

All transformations will be implemented through reproducible Python and SQL procedures.

Transformation documentation will include:

- Original column names and data types.
- Standardized column names and data types.
- Transformation rules.
- Missing-value treatment.
- Derived variable calculations.
- Validation requirements.
- Record exclusions and supporting explanations.

The processed datasets will remain separate from the original source files.

### 6.6 Data Governance and Reporting Standards

- Maintain independent analytical structures for UCI and SPARCS.
- Avoid unsupported patient-level joins.
- Do not attempt to identify individuals within de-identified datasets.
- Publish aggregated analytical results rather than unnecessary record-level information.
- Exclude database credentials and sensitive configuration information from version control.
- Maintain source attribution and documented dataset limitations.
- Update the data dictionary whenever schema definitions or transformation rules change.

### 6.7 Document Maintenance

This data dictionary is a living technical document.

It will be reviewed and updated following:

- Data cleaning and transformation.
- PostgreSQL database development.
- Derived variable implementation.
- KPI validation.
- Statistical analysis.
- Final project documentation and release.

Changes to data definitions, storage types, and analytical rules will be documented through Git version control.

## 7. References

### 7.1 UCI Diabetes Dataset

UCI Machine Learning Repository. Diabetes 130-US Hospitals for Years 1999–2008.

https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008

Source files:

- diabetic_data.csv
- IDS_mapping.csv

### 7.2 New York State SPARCS Dataset

New York State Department of Health. Hospital Inpatient Discharges (SPARCS De-Identified), 2024.

https://health.data.ny.gov/d/sf4k-39ay

Supporting documentation:

- SPARCS inpatient discharge data dictionary.
- New York State Department of Health dataset documentation.

Source file:

- hospital_inpatient_discharges_2024.csv

### 7.3 Internal Project References

| File | Purpose |
|---|---|
| README.md | Project overview and implementation documentation. |
| src/data_profiling.py | Dataset profiling and initial data quality assessment. |
| docs/data_quality_report.md | Documented profiling results, identified issues, and proposed resolutions. |
| docs/development_journal.md | Project development history and technical decisions. |
| requirements.txt | Python dependency specifications. |

### 7.4 Version History

| Version | Date | Description |
|---|---|---|
| 1.0 | December 10, 2026 | Initial pre-cleaning data dictionary covering both source datasets, proposed derived variables, KPI definitions, and data standards. |

**End of Data Dictionary**