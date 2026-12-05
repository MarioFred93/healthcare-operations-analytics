# Healthcare Operations and Patient Analytics

**Author:** Mario Frederick

## Project Overview

Leadership at XYZ Health and Hospital Network is requesting a data analysis to identify patient populations with high readmission rates within a 30-day window and better understand how hospital resources are being allocated and utilized.

The findings could potentially highlight areas of improvement in discharge planning, patient follow-up, and resource allocation while identifying opportunities to reduce unnecessary hospital stays and associated costs.

This project will quantify key performance indicators (KPIs) and identify patterns and factors associated with early and frequent patient readmissions, providing leadership with a clearer understanding of where operational improvements may be needed.

Python will be used to clean, transform, and validate the data before storing it in PostgreSQL. SQL will be used to query the data, identify patterns, and calculate KPIs. Python will also support statistical analysis, while Excel will be used to analyze and independently verify KPIs. Tableau will visualize the findings to support informed business decisions.

## Business Objectives

1. Identify and compare 30-day readmission rates across medical conditions and discharge dispositions.

2. Evaluate hospital resource utilization and investigate potential financial improvement opportunities, including the cost of readmissions compared with outpatient services, where financial data is available.

3. Analyze average and total lengths of hospital stays across patient populations and medical conditions.

4. Identify demographic characteristics and previous hospital utilization patterns associated with early and frequent readmissions.

5. Examine the relationship between medication changes and early patient readmissions to identify patient populations that may benefit from further investigation.

Additional objectives, including average time to readmission and the relationship between discharge planning and readmissions, will be evaluated based on dataset availability.

## Stakeholders

### Chief Operating Officer (COO)

Use hospital utilization metrics to make informed decisions about resource allocation, operational efficiency, and potential reductions in operational expenses.

Key areas of interest:

- Average length of stay
- Total inpatient days
- Hospital resource utilization
- Readmission-related expenses, where available

### Director of Patient Services

Use patient readmission patterns and demographic insights to inform staffing decisions, improve discharge planning protocols, and identify opportunities for more effective outpatient follow-up care.

Key areas of interest:

- 30-day readmission rates
- Patient demographics
- Previous hospital encounters
- Discharge dispositions
- Outpatient follow-up services, where available

### Quality Improvement Department

Evaluate factors associated with patient readmissions, investigate potential gaps in care, and develop evidence-based strategies for improving patient outcomes.

Key areas of interest:

- Early and frequent readmissions
- Medication changes
- Patient medical conditions
- Discharge dispositions
- Patterns associated with readmissions

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data cleaning, transformation, validation, and statistical analysis. |
| PostgreSQL | Relational database management and structured data storage. |
| SQL | Data querying, aggregation, and KPI calculations. |
| DBeaver | Database administration and SQL development. |
| Excel | Exploratory analysis and independent KPI verification. |
| Tableau | Interactive dashboards and data visualization. |
| PyCharm | Python development and debugging. |
| Git | Version control and branch management. |
| GitHub | Repository hosting, project documentation, and collaboration. |

## Project Structure

| Directory/File | Purpose |
|---|---|
| `data/raw/` | Stores original, unmodified datasets. |
| `data/processed/` | Stores cleaned, transformed, and validated datasets. |
| `notebooks/` | Contains Jupyter notebooks for exploratory data analysis and statistical analysis. |
| `src/` | Contains reusable Python scripts, ETL processes, validation functions, database connectors, logging, and helper functions. |
| `sql/` | Contains database schemas and analytical SQL queries. |
| `dashboards/` | Contains Tableau dashboards and supporting visualizations. |
| `reports/` | Contains analytical findings, Excel reports, executive summaries, and business recommendations. |
| `docs/` | Contains business requirements, technical documentation, data dictionaries, and development journals. |
| `tests/` | Contains automated tests for data quality, accuracy, and code functionality. |
| `.gitignore` | Defines files and directories excluded from version control. |
| `requirements.txt` | Records Python dependencies and package versions. |
| `README.md` | Provides the project overview, objectives, structure, and documentation. |

## Project Status

The development environment has been configured, the local Git repository has been initialized and connected to GitHub, and the initial project documentation has been drafted.

The project is currently completing its initial planning phase and preparing to transition into data discovery.

The next phase will focus on dataset acquisition, data profiling, and preliminary exploration to determine which business objectives and analytical requirements can be supported by the available data.