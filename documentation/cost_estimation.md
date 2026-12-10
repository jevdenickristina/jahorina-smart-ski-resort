# AWS Cost Estimation

## 1. Overview

The AWS Pricing Calculator was used to estimate the monthly cost of running the Jahorina Smart Ski Resort data pipeline.

The estimate includes three main AWS services: Amazon S3, AWS Lambda and Amazon Athena. The selected AWS region is US East (N. Virginia).

## 2. Services Included

**Amazon S3**

Used to store the uploaded operational data, external API responses and processed datasets.

**AWS Lambda**

Two Lambda functions are used to collect external data and combine the different sources.

**Amazon Athena**

Used to run SQL queries for data validation and business analysis directly on files stored in S3.

## 3. Cost Assumptions

The estimate is based on the following assumptions:

| Service | Estimated monthly usage |
|---|---|
| Amazon S3 | 1 GB of Standard storage, 100 PUT requests and 100 GET requests |
| AWS Lambda | 2 functions, 60 combined requests, 512 MB memory and 1000 ms assumed execution time |
| Amazon Athena | 5 queries per day, with approximately 0.1 GB scanned per query (15 GB per month) |

These assumptions represent a small proof-of-concept project with limited data storage and processing requirements.

## 4. Estimated Cost

The estimated cost from the AWS Pricing Calculator is:

| Cost measure | Estimated amount |
|---|---:|
| Monthly cost | $0.09 |
| Annual cost | $1.08 |
| Upfront cost | $0.00 |

The estimate covers Amazon S3, AWS Lambda and Amazon Athena.

## 5. Cost Considerations

The solution uses serverless AWS services, so there is no need to maintain continuously running servers.

The actual cost may change depending on the amount of data stored, the number of Lambda executions and the volume of data scanned by Athena.

The estimate is based on the assumptions listed above and should not be considered a guaranteed AWS bill.

## 6. Conclusion

The project is expected to have very low operating costs under the selected assumptions. S3, Lambda and Athena are suitable choices for a small project like this because they provide storage, processing and analysis without requiring expensive infrastructure.
