# Python Code

This folder contains the Python scripts used to generate, collect, prepare and process the data for the Jahorina Smart Ski Resort project.

## Files
- `generate_resort_data.py` – generates synthetic resort operational data.
- `historical_data_preparation.py` – combines the historical operational, weather and holiday data.
- `historical_weather_data_collection.py` – collects historical weather data using the Open-Meteo API.
- `historical_holiday_data_collection.py` – collects public holiday information using the Nager.Date API.
- `lambda_ingestion.py` – code for the first AWS Lambda function, which collects weather and holiday data after a new CSV upload.
- `lambda_transformation.py` – code for the second AWS Lambda function, which combines the data and saves the processed daily CSV file.

## More Information
For a detailed explanation of each script and the complete workflow, check [`documentation/implementation.md`](../documentation/implementation.md).
