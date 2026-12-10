# AWS Cost Estimation

## 1. Overview

The AWS Pricing Calculator was used to estimate the monthly cost of running the Jahorina Smart Ski Resort data pipeline.
The estimate includes three main AWS services: Amazon S3, AWS Lambda and Amazon Athena.

## 2. Services Included

**Amazon S3**

Used to store the uploaded operational data, external API responses and processed datasets.

**AWS Lambda**

Used to run the two functions responsible for collecting external data and combining the different sources.

**Amazon Athena**

Used to run SQL queries for data validation and business analysis.

## 3. Estimated Cost

The estimated cost from the AWS Pricing Calculator is:

| Cost measure | Estimated amount |
|---|---:|
| Monthly cost | $0.09 |
| Annual cost | $1.08 |
| Upfront cost | $0.00 |

The estimate assumes a small project with limited data storage, low number of Lambda executions and occasional Athena queries.

## 4. Cost Considerations

The solution uses serverless AWS services, so there is no need to maintain continuously running servers.
The actual cost may change depending on the amount of data stored, the number of Lambda executions and the volume of data quaried by Athena.

## 5. Conclusion

The project is expected to have very low costs. S3, Lambda and Athena are good choices for a small project like this because they keep costs low and do not require expensive infrastructure.t requiring a large infrastructure budget.






