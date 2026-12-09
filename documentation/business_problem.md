# Business Problem and Project Objectives

## 1. Business Context

Jahorina is a ski resort in Bosnia and Herzegovina where daily visitor demand can vary depending on weather conditions, snowfall, weekends and public holidays.
These changes in demand create operational planning challenges. The resort needs to understand visitor patterns to make better decisions about staffing, lift operations and resource allocation.
For this project, hypothetical scenario was developed in which resort management wants to use data from different sources to better understand daily visitor demand.

## 2. Business Problem

Operational information, weather conditions and public holiday information are stored in separate sources.
Without combining these sources, it is difficult to analyse how external factors may influence visitor demand and daily resort activity.
The main business problem is lack of integrated daily dataset that combines operational information with relevant external data.

## 3. Project Objective

The objective is to build a daily AWS data pipeline that combines three data sources into one dataset ready for analysis.

The project aims to:
- Collect daily resort operational data.
- Retrieve weather information from an external API.
- Retrieve public holiday information from an external API.
- Automatically combine the information using AWS services.
- Store the processed data in Amazon S3.
- Make the final dataset available for SQL analysis using Amazon Athena.

## 4. Data Sources

The solution uses three data sources:
1. Resort operational data - Synthetic daily data containing visitors, ski passes, lift rides and open lifts.
2. Weather data - Daily weather information retrieved from the Open-Meteo API.
3. Public holiday data - Holiday information retrieved from the Nager.Date API.

The operational dataset is synthetic because actual historical operational data from Jahorina was not available. The weather and holiday information is retrieved from external APIs.

## 5. Stakeholders and Business Value

The main stakeholder is resort management.
Other relevant stakeholders include:
- Operations managers responsible for daily resort activities.
- Lift operations teams responsible for lift availability.
- Staff planning teams responsible for workforce allocation.
- Business analysts responsible for analysing demand patterns.

The business value includes:
- Better understanding of demand on weekday and weekend.
- Identifying possible relationships between snowfall and visitor numbers.
- Understanding visitor activity during public holidays.
- Supporting staffing and lift allocation decisions.
- Foundation for future operational dashboards and reporting.
These are potential benefits of the proposed solution and not real measured improvements from deployment.

## 6. Expected Outcome

The expected outcome is an automated and reusable data pipeline that integrates operational, weather and holiday information.
The final dataset can be queried using Amazon Athena to identify demand patterns and support data-driven operational planning

The project is a proof of concept demonstrating how AWS services can be used to address a realistic data integration problem. It is not a system currently deployed or used by Jahorina management.
