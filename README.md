# automated GDP pipeline

# The Problem
A company needs Canada's annual GDP data in Indonesian Rupiah (IDR) with localized column names in Bahasa Indonesia.
Previously, analysts manually duplicated columns, converted currency from USD to IDR, and renamed fields—making the process time-consuming and prone to human error.

# Project Objectives
Automate the processing of Canada's annual GDP data.
Reduce manual effort and minimize human error.
Produce a standardized dataset ready for analysis.
Demonstrate an end-to-end ETL pipeline using modern data engineering tools.

# The Solution
Extracts annual GDP data from an external API.
Cleans and transforms the dataset using Pandas.
Creates an additional GDP column converted from USD to IDR using the latest exchange rate.
Localizes column names into Bahasa Indonesia.
Loads the processed data into PostgreSQL.
Schedules the workflow using Apache Airflow.

# Tech Stack
- python
- pandas
- postgresql
- pgadmin
- docker
- apache airflow

# Architecture
![Architecture](diagram.png)

# ETL Workflow
1. Extract GDP data from an API-Ninjas.
2. Convert the API response into a Pandas DataFrame.
3. Clean and validate the dataset.
4. Convert GDP values from USD to IDR using the latest exchange rate.
5. Rename the columns into Bahasa Indonesia.
6. Load the transformed data into PostgreSQL.
7. Schedule the pipeline with Apache Airflow for automated execution.

# Installation

### Prerequisites
Before running this project, make sure you have installed:
* Docker
* Docker Compose
* Git

### Clone the repository
bash
git clone this repository
cd YOUR_REPOSITORY

## Running the Project

### Start all services

bash
docker compose up -d


This command starts all required services, including:

* PostgreSQL
* Apache Airflow
* Supporting containers

### Verify running containers

bash
docker ps


### Open Airflow

Open your browser and navigate to:

http://localhost:8080 

Log in using your Airflow credentials.

### Run the ETL Pipeline

1. Open the Airflow dashboard.
2. Enable the DAG.
3. Trigger the DAG manually or wait for the scheduled execution.
4. Verify that the transformed data has been loaded into PostgreSQL.



### Open pgadmin
http://localhost:5050 to see the database result

## Future Improvements

This project can be further improved by implementing:

* Data quality validation
* Unit and integration testing
* Better logging and monitoring
* Environment variable management using `.env`
* CI/CD with GitHub Actions
* Cloud deployment
* Data warehouse integration (BigQuery or Snowflake)
* Data transformation using dbt
* Notifications for pipeline failures

