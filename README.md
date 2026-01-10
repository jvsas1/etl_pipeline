# ETL Pipeline application

## Project Overview

This project simulates a real-world business scenario where an ETL (Extract, Transform, Load) pipeline is required to centralize, clean, and analyze data coming from multiple sources and file formats.

The data used in this project is hypothetical. The main objective is to demonstrate how an ETL pipeline can support business decision-making by transforming raw and fragmented data into structured and queryable datasets.

---

## Scenario

An e-commerce company operates across multiple locations, and its business data is stored in different formats, making direct analysis impractical without a proper data engineering process.

## Business Context

The company has the following characteristics:

- Multiple branches across different cities and states  
- Business data stored in heterogeneous formats  
- No centralized database for analytics  
- Need for profitability, performance, and customer insights  

### Data Sources

| Dataset   | Format | Description |
|----------|--------|-------------|
| Customers | CSV | Customer information and geographic location |
| Products  | CSV | Product catalog, pricing, and cost data |
| Orders    | JSON | Sales transactions and order status |

---

## ETL Pipeline Architecture

The pipeline follows ETL architecture implemented in Python.

### Extract

- Reads raw data from CSV and JSON files  
- Handles multiple file formats  
- Loads data into Pandas DataFrames  

Location: `Extraction/extract.py`

---

### Transform

- Cleans and standardizes data  
- Normalizes nested JSON fields  
- Converts data types  
- Handles missing values  
- Applies business rules  
- Saves cleaned datasets to a processed data folder  

Location: `Transform/transform.py`

---

### Load

- Loads transformed data into a SQLite database  
- Creates three relational tables:
  - customers  
  - products  
  - orders  
- Enables SQL-based querying and analysis  

Location: `Load/load.py`

---

## Data Storage

### Processed Data

Transformed datasets are saved as CSV files to ensure traceability and reusability.

Directory: `Processed_Data/`

---

### Database

A SQLite database is generated containing the three core tables, enabling analytical queries and relational joins.

Location: `Database/data.db`

---

## Data Model

The relational data model has the following structure:

- Customers to Orders (one-to-many)  
- Products to Orders (one-to-many)  

This structure enables analysis by:
- City  
- Sales channel  
- Product  
- Order status  

The data model diagram is available in the repository documentation.

---

## Analysis and Business Insights

To demonstrate how the ETL pipeline enables analytics, a set of SQL-based analyses was developed.

Directory: `Analysis/`

### Example Analyses

- City-level profitability  
- Top 10 products by profit  
- Customer geographic distribution  
- Profit, loss, and potential profit by sales channel  

These analyses show how operational data can be transformed into actionable business insights.

---

## Technologies Used

- Python  
- Pandas  
- SQLAlchemy  
- SQLite  
- SQL  
- Pathlib  

---

## Project Objectives

- Simulate a real ETL pipeline scenario  
- Handle heterogeneous data sources  
- Apply data cleaning and transformation logic  
- Centralize data into a relational database  
- Enable SQL-based analytics  
- Demonstrate business-oriented insights  

---

## How to Run the Project

1. Clone the repository  
2. Install the required dependencies  
3. Execute the pipeline:

```bash
python main.py
