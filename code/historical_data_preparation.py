
import boto3
import csv
import json
import io

def lambda_handler(event, context):

    s3 = boto3.client("s3")
    bucket_name = "jahorina-smart-ski-kj-2026"

    # exact S3 locations of our raw source files
    resort_key = (
        "raw data /resort data/"
        "jahorina_resort_daily_2025_2026.csv"
    )

    weather_key = (
        "raw data /weather data/"
        "weather_2025-12-01_to_2026-03-31.json"
    )

    holiday_keys = [
        "raw data /holidays/holidays_2025_BA.json",
        "raw data /holidays/holidays_2026_BA.json"
    ]

    try:
        # read the resort operations CSV
        resort_response = s3.get_object(
            Bucket=bucket_name,
            Key=resort_key
        )

        resort_content = resort_response["Body"].read().decode("utf-8")
        resort_rows = list(csv.DictReader(io.StringIO(resort_content)))

        # read the original weather JSON
        weather_response = s3.get_object(
            Bucket=bucket_name,
            Key=weather_key
        )

        weather_data = json.loads(
            weather_response["Body"].read().decode("utf-8")
        )

        daily_weather = weather_data["daily"]
        weather_by_date = {}

        for i, date in enumerate(daily_weather["time"]):
            weather_by_date[date] = {
                "temperature_2m_mean": daily_weather["temperature_2m_mean"][i],
                "snowfall_sum": daily_weather["snowfall_sum"][i],
                "rain_sum": daily_weather["rain_sum"][i],
                "wind_speed_10m_max": daily_weather["wind_speed_10m_max"][i]
            }

        # read both holiday JSON files
        holidays_by_date = {}

        for holiday_key in holiday_keys:
            holiday_response = s3.get_object(
                Bucket=bucket_name,
                Key=holiday_key
            )

            holiday_data = json.loads(
                holiday_response["Body"].read().decode("utf-8")
            )

            for holiday in holiday_data:
                is_national = holiday.get("global") is True
                counties = holiday.get("counties") or []
                is_republic_srpska = "BA-SRP" in counties

                if is_national or is_republic_srpska:
                    date = holiday["date"]
                    name = holiday.get("localName") or holiday.get("name")

                    holidays_by_date.setdefault(date, [])
                    if name not in holidays_by_date[date]:
                        holidays_by_date[date].append(name)

        # combine all sources using the date
        combined_rows = []

        for resort in resort_rows:
            date = resort["date"]
            weather = weather_by_date.get(date)

            if weather is None:
                raise ValueError(
                    f"Weather data is missing for {date}"
                )

            holiday_names = holidays_by_date.get(date, [])

            combined_rows.append({
                "date": date,
                "visitors": resort["visitors"],
                "ski_passes": resort["ski_passes"],
                "lift_rides": resort["lift_rides"],
                "open_lifts": resort["open_lifts"],
                "temperature_2m_mean": weather["temperature_2m_mean"],
                "snowfall_sum": weather["snowfall_sum"],
                "rain_sum": weather["rain_sum"],
                "wind_speed_10m_max": weather["wind_speed_10m_max"],
                "is_public_holiday": 1 if holiday_names else 0,
                "holiday_name": "; ".join(holiday_names)
            })

        # create the combined CSV in memory
        output = io.StringIO()

        fieldnames = [
            "date",
            "visitors",
            "ski_passes",
            "lift_rides",
            "open_lifts",
            "temperature_2m_mean",
            "snowfall_sum",
            "rain_sum",
            "wind_speed_10m_max",
            "is_public_holiday",
            "holiday_name"
        ]

        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(combined_rows)

        # save the processed dataset in S3
        output_key = "processed data/jahorina_daily_combined.csv"

        s3.put_object(
            Bucket=bucket_name,
            Key=output_key,
            Body=output.getvalue().encode("utf-8"),
            ContentType="text/csv"
        )

        return {
            "statusCode": 200,
            "message": "All three sources successfully combined!",
            "resort_records": len(resort_rows),
            "weather_records": len(weather_by_date),
            "holiday_dates_in_season": sum(
                1 for date in holidays_by_date
                if "2025-12-01" <= date <= "2026-03-31"
            ),
            "combined_records": len(combined_rows),
            "output_file": output_key
        }

    except Exception as error:
        return {
            "statusCode": 500,
            "error": str(error)
        }
