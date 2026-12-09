# Implementation and Code Explanation

## 1. Overview
Jahorina Smart Ski Resort project uses Python and AWS services to collect, combine and analyse daily resort operational data.
The implementation has two main parts:
1. Historical data preparation: collecting and combining the original historical resort, weather and holiday data.
2. Automated daily data pipeline: processing new daily operational uploads and combining them with weather and public holiday data.

The project uses six Python scripts. Each script has a specific role in the data preparation or processing workflow.

## 2. Synthetic Resort Data Generation

**File:** `generate_resort_data.py`

The original resort operational dataset was generated using Python because real historical operational data from Jahorina was not available.
The script creates 121 daily observations covering period from 01.12.2025. to 31.03.2026.

The generated dataset contains five columns:
- `date`: date of operation,
- `visitors`: number of visitors.
- `ski_passes`: number of ski passes sold,
- `lift_rides`: number of lift rides.
- `open_lifts`: number of lifts in operation.

The script uses different factors to create realistic demand patterns:
- Seasonal factors to represent differences between winter months.
- A weekend factor to simulate higher visitor numbers on Saturdays and Sundays.
- Higher demand during the peak of the winter season.
- Random variation to represent daily operating conditions.
- 
A fixed random seed is used so that the same dataset can be generated again.

**Output:** `jahorina_resort_daily_2025_2026.csv`

This is synthetic demonstration data and must not be interpreted as official Jahorina visitor statistics.

## 3. Historical Data Collection

The initial historical dataset required separate downloads of weather and public holiday data.

### 3.1 Historical Weather Download

**File:** `historical_weather_data_collection.py`
This script retrieves historical weather information from the Open-Meteo Archive API.
The request uses the coordinates of Jahorina:
- Latitude: 43.7347
- Longitude: 18.5690
  
The requested weather variables are:
- Mean daily temperature.
- Daily snowfall,
- Daily rainfall,
- Maximum daily wind speed.

The requested period is from 01.12.2025. to 31.03.2026, using the Europe/Sarajevo timezone.

The returned JSON response is saved in Amazon S3 in the historical weather data folder.

**Output:** Historical weather JSON file.

### 3.2 Historical Public Holiday Download

**File:** `historical_holiday_data_collection.py`

This script retrieves public holiday information from the Nager.Date API for Bosnia and Herzegovina.
It requests holiday information for 2025 and 2026.
The API responses are saved as separate JSON files in Amazon S3.
The holiday information is later filtered during historical data preparation. 
National holidays and holidays belonging to Republic of Srpska are included.

**Output:** Two JSON files containing holiday information for 2025 and 2026.

## 4. Historical Data Integration

**File:** `historical_data_preparation.py`

After collecting the three sources, this script combines them into one historical dataset.

The three sources are:
1. Synthetic resort operational CSV,
2. Historical weather JSON from Open-Meteo,
3. Public holiday JSON from Nager.Date.

The script performs the following steps:
1. Reads the operational CSV file from Amazon S3.
2. Reads the historical weather JSON file.
3. Organises weather observations by date.
4. Reads the holiday JSON files for both years.
5. Filters holidays to include national holidays and holidays of Republic of Srpska.
6. Matches the resort and weather information using the date.
7. Adds a public holiday indicator and holiday name.
8. Combines all information into one CSV file.
9. Saves the combined historical dataset in Amazon S3.
The final historical dataset contains 121 daily observations and 11 columns.

**Output:** `jahorina_daily_combined.csv`

This file is used as the historical dataset for the initial business analysis.

## 5. Automated Daily Data Pipeline

The automated pipeline consists of two AWS Lambda functions. Both are triggered by Amazon S3 object-created event notifications.

### 5.1 Lambda 1 – Data Ingestion

**File:** `lambda_ingestion.py`

The first Lambda function collects external data whenever a new operational CSV is uploaded to the `daily-uploads/` folder in Amazon S3.

The function performs the following steps:
1. Receives the S3 event notification.
2. Identifies the uploaded CSV file.
3. Reads the operational record from Amazon S3.
4. Checks that the CSV contains exactly one daily record.
5. Extracts the operational date.
6. Sends a request to the Open-Meteo Archive API for weather information for that date.
7. Sends a request to the Nager.Date API for public holidays in Bosnia and Herzegovina.
8. Filters the holidays to include national holidays and Republic of Srpska holidays.
9. Combines the external API results into one JSON object.
10. Saves the JSON file in the `api-uploads/` folder in Amazon S3.

The function retrieves four weather variables: mean temperature, snowfall, rainfall and maximum wind speed.
The JSON file also contains the operational date and the location of the original operational CSV. This allows the second Lambda function to retrieve the matching operational record.

**Output:** A daily external data JSON file in `api-uploads/`.

### 5.2 Lambda 2 – Daily Data Transformation

**File:** `lambda_transformation.py`

The second Lambda function is triggered when the JSON file is created in the `api-uploads/` folder.
Its purpose is to combine the operational data with the weather and holiday information.

The function performs the following steps:
1. Receives the S3 event notification for the new JSON file.
2. Reads the external data JSON from Amazon S3.
3. Extracts the operational date and original CSV file location.
4. Reads the matching operational CSV.
5. Checks that the CSV contains exactly one record.
6. Checks that the operational date matches the date in the JSON file.
7. Checks that the weather date also matches.
8. Extracts the weather and public holiday information.
9. Combines all three sources into one daily record.
10. Creates a CSV file and uploads it to Amazon S3.

The final daily dataset contains 11 columns:
- Date
- Visitors
- Ski passes
- Lift rides
- Open lifts
- Mean temperature
- Snowfall
- Rainfall
- Maximum wind speed
- Public holiday indicator
- Holiday name

**Output:** A processed daily CSV file saved in `processed data/daily/`.

## 6. Complete Automated Workflow

The final daily process works as follows:
1. A new daily operational CSV is uploaded to Amazon S3 in `daily-uploads/`.
2. The S3 event notification automatically triggers Lambda 1.
3. Lambda 1 retrieves weather and holiday information from the external APIs.
4. Lambda 1 saves the external data JSON in `api-uploads/`.
5. The second S3 event notification automatically triggers Lambda 2.
6. Lambda 2 reads the JSON file and retrieves the matching operational CSV.
7. Lambda 2 validates the dates and combines all three data sources.
8. The final daily CSV is saved in `processed data/daily/`.
9. Amazon Athena can query the processed data using SQL.

This process demonstrates how new daily records can be automatically collected, combined and prepared for analysis without manually running both Lambda functions.

## 7. Data Analysis with Amazon Athena

Amazon Athena is used to query the processed datasets stored in Amazon S3.

SQL queries are used for:
- Creating external tables.
- Checking missing values and data quality.
- Comparing weekday and weekend visitor demand.
- Analysing public holiday demand.
- Analysing visitor numbers across snowfall categories.
- Comparing operational activity across demand categories.
- Combining historical records with new daily observations.

The historical dataset contains 121 observations. Three additional daily test records were processed through the automated pipeline.
The final Athena view contains 123 unique dates. It combines the historical data with the new daily observations and prioritises daily updates when dates overlap.

## 8. Important Implementation Notes

- Resort operational dataset is synthetic and it was just created for demonstration purposes.
- Weather information is retrieved from the Open-Meteo Archive API.
- Public holiday information is retrieved from the Nager.Date API.
- The historical download scripts were used for initial data preparation.
- The two Lambda functions implement the automated daily workflow.
- Amazon S3 event notifications directly trigger the Lambda functions. EventBridge is not used in the implemented pipeline as it was previous planned.
- Amazon Athena is used for SQL quaries for data validation and business analysis.
