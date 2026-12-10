# Key Performance Indicators (KPIs)

## 1. Overview

Several KPIs were used to check the quality of the data and the performance of the pipeline.
The KPIs focus on data collection, data completeness, matching between sources and Lambda execution time.

## 2. Weather Data Collection

**Target:** At least 95%.

The purpose is to check whether the required weather information was successfully collected.
- Expected observations: 121.
- Collected weather observations: 121.
- Success rate: 100%.

The result is above the target, meaning that weather information was available for all historical dates.

## 3. Valid Operational Data

**Target:** At least 98%.

This KPI checks whether the operational records contain all required values.
- Expected rows: 121.
- Valid rows: 121.
- Valid data rate: 100%.

All historical operational records passed the data completeness check.

## 4. Date Matching

**Target:** At least 95%.

This KPI measures whether operational records can be matched with weather information using the date.
- Operational dates: 121.
- Matched weather dates: 121.
- Matching rate: 100%.

This shows that all historical operational dates had corresponding weather information.

## 5. Lambda Execution Time

**Target:** Below 5 minutes.

Lambda execution time was checked using Amazon CloudWatch.

The recorded execution times during the tests were:
- Minimum: 96.12 milliseconds.
- Average: 699 milliseconds.
- Maximum: 1,147 milliseconds.

All recorded executions were below the target.
These measurements refer to individual Lambda executions during testing.

## 6. KPI Summary

| KPI | Target | Result | Status |
|---|---:|---:|---|
| Weather collection | ≥95% | 100% | Achieved |
| Valid operational rows | ≥98% | 100% | Achieved |
| Date matching | ≥95% | 100% | Achieved |
| Lambda execution time | <5 min | Max. 1.147 sec | Achieved |

## 7. Conclusion

All four KPIs reached their targets during testing. This shows that the pipeline successfully processed the synthetic data, collected the weather information and matched the records using dates.

Both Lambda functions also completed their individual tests within the expected time.

Since the operational data was simulated, these results show that the pipeline works technically, but it would still need to be tested with real resort data.
