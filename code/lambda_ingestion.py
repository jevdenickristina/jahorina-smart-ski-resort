# Final lambda ingestion

import boto3
import csv
import json
import io
import urllib.request
import urllib.parse
from urllib.parse import unquote_plus

s3 = boto3.client("s3")

BUCKET = "jahorina-smart-ski-kj-2026"


def lambda_handler(event, context):

    print("RECEIVED EVENT:", json.dumps(event))

    # identify the uploaded operational CSV
    record = event["Records"][0]

    operational_key = unquote_plus(
        record["s3"]["object"]["key"]
    )

    # process only files from the daily uploads folder
    if not operational_key.startswith("daily-uploads/"):
        print(
            "Ignoring file outside daily-uploads folder:",
            operational_key
        )
        return {
            "statusCode": 200,
            "message": "File ignored"
        }

    # read the uploaded CSV from S3
    response = s3.get_object(
        Bucket=BUCKET,
        Key=operational_key
    )

    content = response["Body"].read().decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(content)))

    if not rows:
        raise ValueError("The uploaded CSV is empty")

    if len(rows) != 1:
        raise ValueError(
            "Please upload a CSV containing exactly one daily record"
        )

    operational_date = rows[0]["date"]
    year = operational_date[:4]

    # retrieve weather information from Open-Meteo
    weather_url = (
        "https://archive-api.open-meteo.com/v1/archive?"
        + urllib.parse.urlencode({
            "latitude": 43.7347,
            "longitude": 18.5690,
            "start_date": operational_date,
            "end_date": operational_date,
            "daily": (
                "temperature_2m_mean,"
                "snowfall_sum,"
                "rain_sum,"
                "wind_speed_10m_max"
            ),
            "timezone": "Europe/Sarajevo"
        })
    )

    with urllib.request.urlopen(weather_url, timeout=30) as response:
        weather_data = json.loads(
            response.read().decode("utf-8")
        )

    if not weather_data.get("daily", {}).get("time"):
        raise ValueError("No weather data returned for this date")

    # retrieve public holiday information from Nager.Date
    holiday_url = (
        f"https://date.nager.at/api/v3/PublicHolidays/{year}/BA"
    )

    with urllib.request.urlopen(holiday_url, timeout=30) as response:
        holiday_data = json.loads(
            response.read().decode("utf-8")
        )

    matching_holidays = []

    for holiday in holiday_data:
        is_national = holiday.get("global") is True
        counties = holiday.get("counties") or []
        is_republic_srpska = "BA-SRP" in counties

        if (
            holiday["date"] == operational_date
            and (is_national or is_republic_srpska)
        ):
            matching_holidays.append(
                holiday.get("localName") or holiday.get("name")
            )

    # combine the external API results into one JSON file
    external_data = {
        "operational_date": operational_date,
        "operational_csv_key": operational_key,
        "weather": weather_data["daily"],
        "holidays": matching_holidays
    }

    output_key = (
    "api-uploads/"
    f"external_data_{operational_date}.json"
    )

    # save the original API results in S3
    s3.put_object(
        Bucket=BUCKET,
        Key=output_key,
        Body=json.dumps(external_data).encode("utf-8"),
        ContentType="application/json"
    )

    return {
        "statusCode": 200,
        "message": "External data successfully collected",
        "operational_date": operational_date,
        "operational_csv": operational_key,
        "weather_records": len(weather_data["daily"]["time"]),
        "holidays_found": len(matching_holidays),
        "output_file": output_key
    }
