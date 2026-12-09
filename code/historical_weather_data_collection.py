import boto3
import urllib.request
import json

def lambda_handler(event, context):

    # connect to Amazon S3
    s3 = boto3.client("s3")
    bucket_name = "jahorina-smart-ski-kj-2026"

    # Open-Meteo historical weather API
    url = (
        "https://archive-api.open-meteo.com/v1/archive"
        "?latitude=43.7347"
        "&longitude=18.5690"
        "&start_date=2025-12-01"
        "&end_date=2026-03-31"
        "&daily=temperature_2m_mean,snowfall_sum,"
        "rain_sum,wind_speed_10m_max"
        "&timezone=Europe%2FSarajevo"
    )

    try:
        # request weather data from the API
        with urllib.request.urlopen(url, timeout=30) as response:
            weather_data = json.loads(response.read().decode("utf-8"))

        # save the original API response in S3
        file_key = (
            "raw data /weather data/"
            "weather_2025-12-01_to_2026-03-31.json"
        )

        s3.put_object(
            Bucket=bucket_name,
            Key=file_key,
            Body=json.dumps(weather_data, indent=2).encode("utf-8"),
            ContentType="application/json"
        )

        return {
            "statusCode": 200,
            "message": "Weather data successfully retrieved and saved!",
            "number_of_days": len(weather_data["daily"]["time"]),
            "s3_file": file_key
        }

    except Exception as error:
        return {
            "statusCode": 500,
            "error": str(error)
        }
