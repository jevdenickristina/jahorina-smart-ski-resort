# Implementation and Code Explanation

## 1. Overview

The Jahorina Smart Ski Resort project brings together synthetic resort operational data with weather and public holiday information from external sources.

The implementation has two main parts:
- Preparing and combining the historical data.
- Building an automated pipeline for daily data collection and processing using AWS Lambda.

Python is used to generate, collect and process the data. Amazon S3 is used to store the files, while Amazon Athena is used to run SQL queries and analyse the results.

## 2. Synthetic Resort Data Generation

**File:** `generate_resort_data.py`

Since real historical visitor data from Jahorina Ski Resort was not available, I created a synthetic dataset using Python.
The dataset contains 121 daily observations, covering the period from 01.12.2025. to 31.03.2026.

It includes the following variables:
- `date` – the date of each observation
- `visitors` – the number of visitors per day
- `ski_passes` – the number of ski passes sold
- `lift_rides` – the number of lift rides
- `open_lifts` – the number of lifts in operation

The data generation takes into account factors such as weekends, seasonal patterns and daily changes in visitor numbers. The dataset is simulated for this project and does not represent actual visitor statistics from Jahorina.

## 3. Historical Weather Data Collection

**File:** `historical_weather_data_collection.py`

This script collects historical weather data for Jahorina using the Open-Meteo API.
The data covers the same period as the synthetic operational dataset. It includes daily temperature, snowfall, rainfall and maximum wind speed.
After collection, the weather data is saved as a JSON file in Amazon S3.

## 4. Historical Public Holiday Data Collection

**File:** `historical_holiday_data_collection.py`

This script collects public holiday information using the Nager.Date API.
It retrieves holiday information for Bosnia and Herzegovina for 2025 and 2026 year. The data includes national holidays as well as holidays specific to the Republic of Srpska (`BA-SRP`).
The collected information is saved as a JSON file in Amazon S3.

## 5. Historical Data Preparation

**File:** `historical_data_preparation.py`

This script brings together the three historical data sources:
1. Synthetic resort operational data.
2. Historical weather data.
3. Public holiday information.

The files are read from Amazon S3 and matched using the `date` column. This allows information from all three sources to be combined into one dataset.
The final file is saved as `jahorina_daily_combined.csv`.
It contains 121 daily observations and is used for the initial business analysis in Amazon Athena.

## 6. Automated Data Ingestion

**File:** `lambda_ingestion.py`

This script is used in the first AWS Lambda function, called `jahorina-data-ingestion`.

When a new operational CSV file is uploaded to the `daily-uploads/` folder in Amazon S3, S3 event notification automatically starts the Lambda function.

The function performs the following steps:
1. Reads the newly uploaded operational CSV file.
2. Collects the corresponding weather data from the Open-Meteo API.
3. Retrieves public holiday data from the Nager.Date API.
4. Prepares the collected external data.
5. Saves the API results as a JSON file in the `api-uploads/` folder in Amazon S3.

This means that the weather and holiday information can be collected automatically whenever a new operational file is uploaded.

## 7. Automated Data Transformation

**File:** `lambda_transformation.py`

This script is used in the second AWS Lambda function, called `jahorina-daily-data-pipeline`.

The function starts automatically when a new JSON file is created in the `api-uploads/` folder.

It then:
1. Reads the operational CSV file.
2. Reads the related weather and holiday JSON data.
3. Combines all the information using the date column.
4. Prepares the final daily dataset.
5. Saves the combined CSV file in the `processed data/daily/` folder in Amazon S3.

The result is one daily file containing the operational, weather and public holiday information.

## 8. Complete Automated Workflow

The complete process works as:
1. A new operational CSV file is uploaded to Amazon S3.
2. The upload automatically triggers the first Lambda function.
3. The first function collects weather and public holiday information from the external APIs.
4. The collected API data is saved as JSON in S3.
5. The new JSON file triggers the second Lambda function.
6. The second function combines the operational, weather and holiday data.
7. The final combined CSV file is saved in S3.
8. Amazon Athena can then be used to query and analyse the processed data.

Both Lambda functions are connected through direct S3 event notifications. This means that the process can run automatically without manually starting each function after a new operational CSV file is uploaded.

## 9. Data Analysis Using Amazon Athena

Amazon Athena is used to analyse the files stored in Amazon S3. It allows SQL queries to be run directly on the data without setting up a separate database server.

The SQL queries are used to explore visitor demand and how it relates to weekends, public holidays, weather conditions and resort operations.

The historical dataset is kept separate from the new daily test records.

To test the automated pipeline, three additional synthetic records were uploaded and processed:
- 15th of January 2026.
- 25th of November 2026.
- 3rd of December 2026.

An Athena view called `jahorina_all_data` was created to bring together the historical data and the new daily updates. It also handles overlapping dates by keeping the newer daily records.

The final view contains **123 unique daily records**, covering the period from 01.12.2025. to 03.12.2026.

## 10. Implementation Notes and Limitations

The main tools and services used in the project are:
- **Python:** Used for generating, collecting and preparing data.
- **Open-Meteo API:** Provides historical and daily weather information.
- **Nager.Date API:** Provides public holiday information.
- **Amazon S3:** Stores the uploaded files, API responses and processed datasets.
- **AWS Lambda:** Automates data collection and transformation.
- **Amazon Athena:** Runs SQL queries for data quality checks and business analysis.
- **Amazon CloudWatch:** Provides Lambda logs and monitoring.

There are also some limitations to consider. The resort operational data is simulated and the historical dataset covers only four months. The project is therefore a proof of concept rather than a live system used by Jahorina management.

If the project were developed further, real daily data from the resort could replace the synthetic data. This would make it possible to analyse actual visitor demand and provide more useful information for decisions about staffing, lift operations and daily resource planning.
