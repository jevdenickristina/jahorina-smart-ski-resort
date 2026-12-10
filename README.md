# Jahorina Smart Ski Resort

## 1. Project Overview

This project focuses on building a small AWS data pipeline for Jahorina Ski Resort. The main idea is to combine resort operational data with weather and public holiday data to create one dataset that can be used for analysis.
The project demonstrates how different data sources can be collected, combined and processed automatically using Python and AWS services.
It was developed as a proof of concept and not a real, live system used by Jahorina management.

## 2. Business Problem

Visitor numbers at ski resort can change depending on weekends, weather conditions, snowfall and public holidays.
This makes daily planning more difficult, especially when it comes to staffing, lift operations and other resources.
The project aims to bring these different types of information together so that resort management could better understand visitor demand and make more informed operational decisions.

## 3. Data Sources and Project Resources

The project uses three data sources:

| Data source | Data owner | Description | Format | Access method |
|---|---|---|---|---|
| Resort operational data | Created for this project | Synthetic daily visitor numbers, ski passes, lift rides and open lifts | CSV | Manual upload to Amazon S3 |
| Open-Meteo API | Open-Meteo | Daily temperature, snowfall, rain and wind information | JSON | Public API request |
| Nager.Date API | Nager.Date | Public holidays in Bosnia and Herzegovina, including relevant Republic of Srpska holidays | JSON | Public API request |

The operational dataset contains 121 daily observations covering the period from 01.12.2025 to 31.03.2026.

Since real historical operational data was not available, these values were created for demonstration purposes. Weather and public holiday information were collected from external APIs.

All three sources are connected using the date column. The external APIs are accessed through public endpoints whenever a new operational CSV file is uploaded. Their published terms of use and request limits should be respected.

The project uses small CSV and JSON files and does not include personal or sensitive visitor information.

## 4. AWS Architecture and Services

The project uses a serverless architecture, where AWS manages the infrastructure and the processing runs automatically when new data is uploaded, without the need to manage servers ourselves. 

The main AWS services are:
- **Amazon S3:** Stores the uploaded operational files, API responses and processed datasets.
- **AWS Lambda:** Two functions automatically collect external data and combine the different sources.
- **Amazon Athena:** Runs SQL queries directly on the data stored in S3.
- **Amazon CloudWatch:** Provides logs and monitoring for the Lambda functions.
  
The project was made in the AWS US East (N. Virginia) region.

### How the pipeline works?

1. A new operational CSV file is uploaded to the `daily-uploads/` folder in S3.
2. An S3 event notification automatically triggers the first Lambda function.
3. The first function retrieves weather and public holiday information from the external APIs.
4. The API responses are saved as JSON files in the `api-uploads/` folder.
5. The new JSON file triggers the second Lambda function.
6. The second function combines the operational, weather and holiday data using the date.
7. The final combined CSV file is saved in the `processed data/daily/` folder.
8. Amazon Athena is used to query and analyse the processed data.

The two Lambda functions are connected through direct S3 event notifications.

## 5. Business Analysis and Results

Amazon Athena was used to explore the relationship between visitor demand, weather conditions, public holidays and resort operations.

The main analyses include:
- Weekday and weekend visitor comparison
- Public holiday and regular day comparison
- Visitor numbers across different snowfall categories
- Visitor demand compared with lift operations

Some of the main findings from the historical synthetic dataset were:
- Average number of visitors was 41.8% higher on weekend compared to weekday.
- Average number of visitors on public holidays weas 25.2% higher than on regular days.
- Moderate snowfall days had the highest average number of visitors, at approximately 902 visitors.
- Lift rides increased with higher visitor demand.

These results show possible patterns in the simulated dataset, but they should not be taken as actual visitor pattern at Jahorina.

## 6. Data Quality and Pipeline Testing

The pipeline was tested using the historical dataset and three additional daily records.

The technical checks showed:
- Weather data collection: 100% (121 out of 121 records).
- Valid operational records: 100% (121 out of 121 records).
- Operational and weather date matching: 100% (121 out of 121 records).

The three additional test records were uploaded for 15th of January 2026, 25th of November 2026 and 3rd of December 2026.

An Athena view called `jahorina_all_data` combines the historical data with the new daily updates. It keeps one record per date and prioritises newer updates when dates overlap.

The final view contains 123 unique daily records, covering period from 01.12.2025. to 03.12.2026.

## 7. AWS Cost Estimation

The AWS Pricing Calculator was used to estimate the cost of running the pipeline.

The estimate includes Amazon S3, AWS Lambda and Amazon Athena.

| Cost | Estimate |
|---|---:|
| Monthly cost | $0.09 |
| Annual cost | $1.08 |
| Upfront cost | $0.00 |

This estimate is based on the small workload and usage assumptions entered in the Pricing Calculator.

## 8. Project Limitations

There are a few limitations in this project:
- The resort operational data is synthetic and unfortunately does not represent real visitor statistics.
- The historical dataset covers only one winter season (four months).
- The public holiday comparison is based on only four holiday observations.

In the future, the project could be improved by using real resort data, collecting information over several seasons and creating a dashboard to make the results easier for managers to understand.

## 9. Repository Structure

The repository is organised into the following folders:
- `code/` – Python scripts used for data generation, collection and processing.
- `documentation/` – Project explanation, architecture, implementation, analysis, KPIs, costs and limitations.
- `sql/` – SQL queries used in Amazon Athena.
- `prompts/` – The prompt used to define the synthetic operational dataset.
- `evidence/` – Screenshots showing the AWS implementation, testing, analysis and cost estimation.

## 10. Conclusion

This project demonstrates how different data sources can be combined into one dataset using Python and AWS services.
The automated pipeline successfully collects external information, processes the data and makes it available for analysis in Amazon Athena.

Although the project uses simulated operational data, it provides a practical example of how a similar solution could support planning and decision-making at a ski resort in the future.
