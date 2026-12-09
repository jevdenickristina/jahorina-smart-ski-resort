import boto3
import urllib.request
import json

def lambda_handler(event, context):

    s3 = boto3.client("s3")
    bucket_name = "jahorina-smart-ski-kj-2026"

    years = [2025, 2026]
    saved_files = []

    try:
        for year in years:

            # Nager.Date API for Bosnia and Herzegovina
            url = f"https://date.nager.at/api/v3/PublicHolidays/{year}/BA"

            # retrieve holiday data
            with urllib.request.urlopen(url, timeout=30) as response:
                holiday_data = json.loads(
                    response.read().decode("utf-8")
                )

            # save the original API response in S3
            file_key = (
                f"raw data /holidays/"
                f"holidays_{year}_BA.json"
            )

            s3.put_object(
                Bucket=bucket_name,
                Key=file_key,
                Body=json.dumps(
                    holiday_data, indent=2, ensure_ascii=False
                ).encode("utf-8"),
                ContentType="application/json"
            )

            saved_files.append({
                "year": year,
                "number_of_holidays": len(holiday_data),
                "s3_file": file_key
            })

        return {
            "statusCode": 200,
            "message": "Holiday data successfully retrieved and saved!",
            "files": saved_files
        }

    except Exception as error:
        return {
            "statusCode": 500,
            "error": str(error)
        }
