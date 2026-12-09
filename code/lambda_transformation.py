# Final lambda daily data pipeline 

import boto3
import csv
import json
import io
from urllib.parse import unquote_plus

s3 = boto3.client("s3")

BUCKET = "jahorina-smart-ski-kj-2026"


def lambda_handler(event, context):

    try:
        # identify the new API JSON file
        record = event["Records"][0]

        api_key = unquote_plus(record["s3"]["object"]["key"])

        response = s3.get_object(
            Bucket=BUCKET,
            Key=api_key
        )

        external_data = json.loads(
            response["Body"].read().decode("utf-8")
        )

        date = external_data["operational_date"]
        operational_key = external_data["operational_csv_key"]

        # read the matching operational CSV
        response = s3.get_object(
            Bucket=BUCKET,
            Key=operational_key
        )

        content = response["Body"].read().decode("utf-8")
        rows = list(csv.DictReader(io.StringIO(content)))

        if len(rows) != 1:
            raise ValueError(
                "Expected exactly one operational record"
            )

        resort = rows[0]

        if resort["date"] != date:
            raise ValueError("Operational date does not match API date")

        # extract the daily weather information
        weather = external_data["weather"]

        if weather["time"][0] != date:
            raise ValueError("Weather date does not match operational date")

        # extract public holiday information
        holidays = external_data.get("holidays", [])

        # combine all three sources
        combined_row = {
            "date": date,
            "visitors": resort["visitors"],
            "ski_passes": resort["ski_passes"],
            "lift_rides": resort["lift_rides"],
            "open_lifts": resort["open_lifts"],
            "temperature_2m_mean": weather["temperature_2m_mean"][0],
            "snowfall_sum": weather["snowfall_sum"][0],
            "rain_sum": weather["rain_sum"][0],
            "wind_speed_10m_max": weather["wind_speed_10m_max"][0],
            "is_public_holiday": 1 if holidays else 0,
            "holiday_name": "; ".join(holidays)
        }

        # create the processed daily CSV
        output = io.StringIO()

        fieldnames = list(combined_row.keys())

        writer = csv.DictWriter(
            output,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerow(combined_row)

        # save one processed file per date
        output_key = (
            f"processed data/daily/"
            f"jahorina_daily_{date}.csv"
        )

        s3.put_object(
            Bucket=BUCKET,
            Key=output_key,
            Body=output.getvalue().encode("utf-8"),
            ContentType="text/csv"
        )

        return {
            "statusCode": 200,
            "message": "Daily data successfully processed",
            "date": date,
            "processed_records": 1,
            "output_file": output_key
        }

    except Exception as error:
        print(f"Processing failed: {str(error)}")

        return {
            "statusCode": 500,
            "error": str(error)
        }
