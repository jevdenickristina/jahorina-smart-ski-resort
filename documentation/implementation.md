# Implementation and Code Explanation

## 1. Overview

The Jahorina Smart Ski Resort project combines synthetic resort operational data with external weather and public holiday information.

The implementation consists of two main stages:

- Historical data preparation and integration.
- Automated daily data ingestion and transformation using AWS Lambda.

Python is used for data generation, collection and processing, while Amazon S3 stores the data and Amazon Athena supports SQL analysis.

## 2. Synthetic Resort Data Generation

**File:** `generate_resort_data.py`

Since real historical operational data from Jahorina was not available, a synthetic dataset was generated using Python.

The dataset contains 121 daily observations covering 1 December 2025 to 31 March 2026.

It includes the following variables:

- `date` – observation date.
- `visitors` – daily visitor count.
- `ski_passes` – number of ski passes sold.
- `lift_rides` – number of lift rides.
- `open_lifts` – number of operating lifts.

The generation process considers weekend demand, seasonal patterns and daily variation. The dataset is simulated and does not represent actual Jahorina visitor statistics.

## 3. Historical Weather Data Collection

**File:** `historical_weather_download.py`

This script retrieves historical weather information for Jahorina using the Open-Meteo API.

The data covers the same period as the synthetic operational dataset. It includes daily temperature, snowfall, rain and wind information.

The collected data is saved as a JSON file in Amazon S3.

## 4. Historical Public Holiday Data Collection

**File:** `historical_holiday_download.py`

This script retrieves public holiday information using the Nager.Date API.

It collects holiday information for Bosnia and Herzegovina for 2025 and 2026, including national holidays and holidays for the Republic of Srpska (`BA-SRP`).

The results are saved as a JSON file in Amazon S3.

## 5. Historical Data Preparation

**File:** `historical_data_preparation.py`

This script combines the three historical data sources:

1. Synthetic resort operational data.
2. Historical weather data.
3. Public holiday information.

The files are read from Amazon S3 and matched using the date column.

The resulting combined dataset is saved as:

`jahorina_daily_combined.csv`

It contains 121 daily observations and is used for the initial business analysis in Amazon Athena.

## 6. Automated Data Ingestion

**File:** `lambda_ingestion.py`

This script is used in the first AWS Lambda function, `jahorina-data-ingestion`.

When a new operational CSV file is uploaded to the `daily-uploads/` folder in Amazon S3, an S3 event notification automatically triggers the function.

The function:

1. Detects and reads the new operational CSV file.
2. Retrieves the corresponding weather information from the Open-Meteo API.
3. Retrieves public holiday information from the Nager.Date API.
4. Prepares the external API data.
5. Saves the collected information as JSON in the `api-uploads/` folder in Amazon S3.

## 7. Automated Data Transformation

**File:** `lambda_transformation.py`

This script is used in the second AWS Lambda function, `jahorina-daily-data-pipeline`.

The function is automatically triggered when the JSON file is created in the `api-uploads/` folder.

It:

1. Reads the operational CSV file.
2. Reads the corresponding weather and holiday JSON data.
3. Combines the information using the date column.
4. Prepares the final enriched daily dataset.
5. Saves the resulting CSV file in the `processed data/daily/` folder in Amazon S3.

## 8. Complete Automated Workflow

The automated pipeline follows this sequence:

1. A new operational CSV file is uploaded to Amazon S3.
2. The upload triggers the first Lambda function.
3. The first function retrieves weather and holiday information from external APIs.
4. The API information is saved as JSON in S3.
5. The JSON upload triggers the second Lambda function.
6. The second function combines the operational, weather and holiday data.
7. The final enriched daily CSV is saved in S3.
8. Amazon Athena can query the processed data.

The two Lambda functions are connected through direct S3 event notifications. Therefore, the process can run automatically after a new operational CSV file is uploaded.

## 9. Data Analysis Using Amazon Athena

Amazon Athena is used to query the data stored in Amazon S3 without requiring a separate database server.

SQL queries support the analysis of visitor demand and its relationship with operational activity, weather conditions and public holidays.

The historical dataset is kept separate from the new daily test observations.

Three additional synthetic test records were processed through the automated pipeline:

- 15 January 2026.
- 25 November 2026.
- 3 December 2026.

An Athena view named `jahorina_all_data` combines the historical dataset and new daily updates. It also removes duplicate dates by prioritising newer daily records.

The final view contains 123 unique daily records, covering 1 December 2025 to 3 December 2026.

Future daily files can be included in queries through the same view without manually recreating it.

## 10. Implementation Notes and Limitations

- Resort operational data is synthetic and was created for demonstration purposes.
- Weather information comes from the Open-Meteo API.
- Public holiday information comes from the Nager.Date API.
- Amazon S3 stores operational uploads, API responses and processed datasets.
- AWS Lambda automates ingestion and transformation.
- Direct S3 event notifications trigger the Lambda functions.
- Amazon Athena supports SQL-based analysis.
- Amazon CloudWatch provides Lambda logs and monitoring.

The project represents a proof of concept, not a system currently deployed or used by Jahorina management.

In a real-world implementation, synthetic operational data could be replaced with actual daily information from the resort's ticketing and lift systems. The pipeline could then support management decisions related to staffing, lift allocation and daily resource planning.
