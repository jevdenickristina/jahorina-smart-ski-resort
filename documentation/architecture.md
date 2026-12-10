# AWS Architecture

## 1. Architecture Overview

The project uses AWS services to bring together resort operational data, weather data and public holiday data in one place.
Amazon S3 is used to store the different data files, while AWS Lambda automates the process of collecting and combining the information. Amazon Athena is then used to analyse the final dataset.
The pipeline consists of two Lambda functions that work together and that are triggered automatically when new files are uploaded to Amazon S3.

## 2. Data Sources

The pipeline uses three different data sources:
- **Resort operational data:** Synthetic CSV file containing daily visitor numbers, ski passes sold, lift rides and the number of open lifts.
- **Weather data:** Retrieved from the Open-Meteo API, providing information such as temperature, snowfall, rain and wind.
- **Public holiday data:** Retrieved from the Nager.Date API to identify relevant public holidays in Bosnia and Herzegovina.
Combining these sources makes it possible to look at visitor demand according to weather conditions and public holidays.

## 3. AWS Services

The solution uses the following AWS services:

**Amazon S3**

S3 is the main storage for this project. It stores the uploaded operational CSV files, the API responses in JSON format and the final processed datasets.

**AWS Lambda**

Two Lambda functions are used to automate the pipeline:
- The first function, `jahorina-data-ingestion`, reads a newly uploaded operational CSV file and collects the corresponding weather and holiday information from the external APIs.
- The second function, `jahorina-daily-data-pipeline`, combines the operational data with the weather and holiday data and creates the final daily CSV file.

**Amazon Athena**

Athena is used to run SQL queries directly on the data stored in S3. It allows the combined dataset to be analysed without setting up a separate database server.

**Amazon CloudWatch**

CloudWatch provides logs and monitoring information for the Lambda functions. It helps check whether the functions have executed successfully and makes it easier to identify errors.

## 4. How the Pipeline Works

The process starts when a new daily operational CSV file is uploaded to the `daily-uploads/` folder in the S3 bucket.
This upload automatically triggers the first Lambda function. It reads the operational data and retrieves the relevant weather and public holiday information using the two external APIs.
The collected API information is then saved as a JSON file in the `api-uploads/` folder. When this JSON file is created, another S3 event notification triggers the second Lambda function. This function reads the available files, combines the information based on the date and creates the final combined daily dataset.
The resulting CSV file is saved in the `processed data/daily/` folder in S3 and can then be queried using Amazon Athena.

## 5. Automation

An important part of the solution is that the two Lambda functions are connected through S3 event notifications.
This means that the pipeline does not need to be started manually every time new data arrives. Uploading a new operational CSV starts the ingestion process and the creation of the API JSON file starts the transformation process.
As a result, the same workflow can be repeated whenever new daily operational data becomes available.

## 6. Architecture Design Choices

Three main design choices were made for this project:

**Data Lake**

Amazon S3 was selected as the main storage because it can store different types of data, including CSV and JSON files, in one central location. This makes it suitable for combining information from different sources.

**Batch Processing**

The project uses batch processing because data is collected and processed when a new daily operational CSV file is uploaded. Continuous real-time processing is not necessary for this use case.

**Serverless Architecture**

The project uses a serverless architecture, where AWS manages the infrastructure and processing runs automatically when new data is uploaded. Lambda functions run only when triggered, so there is no need to manage continuously running servers.

## 7. Architecture Benefits

The architecture was designed to be simple, flexible and relatively inexpensive to run.

Using S3 for storage and Lambda for processing avoids the need to maintain a continuously running server. The two-stage process also separates data collection from data transformation, making the pipeline easier to understand and maintain.

Finally, Athena provides a straightforward way to analyse the processed information and explore patterns in visitor demand.
## 8. Architecture Diagram

```mermaid
flowchart TD
    A["Daily operational CSV"] --> B["Amazon S3: daily-uploads/"]
    B -->|S3 event notification| C["Lambda 1: Data Ingestion"]
    C --> D["Open-Meteo API"]
    C --> E["Nager.Date API"]
    D --> C
    E --> C
    C --> F["Amazon S3: api-uploads/"]
    F -->|S3 event notification| G["Lambda 2: Data Transformation"]
    G --> H["Amazon S3: processed data/daily/"]
    H --> I["Amazon Athena"]
    C -.-> J["Amazon CloudWatch"]
    G -.-> J
```




