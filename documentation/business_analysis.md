# Business Analysis and Results

## 1. Overview

After combining the operational, weather and public holiday data, Amazon Athena was used to analyse visitor demand and identify patterns that could be useful for resort management.

The analysis focuses on four areas:
- Weekday and weekend visitor demand
- Public holiday visitor demand
- The relationship between snowfall and visitor numbers
- Visitor demand and operational activity
- 
The analysis uses the original historical dataset of 121 synthetic daily observations, covering period from 01.12.2025. to 31.03.2026.

## 2. Weekday vs. Weekend Analysis

The first analysis compares the average number of visitors on weekdays and weekends.

| Measure | Weekdays | Weekends |
|---|---:|---:|
| Number of days | 87 | 34 |
| Average visitors | 663.01 | 940.56 |
| Maximum visitors | 1,047 | 1,430 |
| Minimum visitors | 428 | 599 |

The results show that weekends had larger number of visitors. Average weekend demand was approximately 41.8% higher than weekday demand.
This suggests that weekends are busier periods and may require more attention when planning staffing and lift operations.

## 3. Public Holiday Analysis

The second analysis compares visitor numbers on public holidays and regular days.

| Measure | Public holidays | Regular days |
|---|---:|---:|
| Number of days | 4 | 117 |
| Average visitors | 919.75 | 734.89 |
| Maximum visitors | 1,008 | 1,430 |

Average visitor numbers were approximately 25.2% higher on public holidays than on regular days.
However, only four public holidays were included in the historical dataset. Therefore, in order to provide some significant conclusions, we would need larger dataset.

## 4. Snowfall Analysis

The third analysis examines visitor numbers across different snowfall categories.

| Snowfall category | Number of days | Average visitors |
|---|---:|---:|
| No snowfall | 76 | 699.04 |
| Light (0–1 cm) | 23 | 782.78 |
| Moderate (>1–5 cm) | 9 | 902.44 |
| Heavy (>5 cm) | 13 | 800.62 |

The results show that the moderate snowfall category had the highest average visitor numbers.
This suggests that weather conditions may be relevant when analysing visitor demand. 

## 5. Operational Capacity Analysis

The final analysis groups days into three visitor demand categories:
- Low demand: fewer than 600 visitors.
- Medium demand: 600 to fewer than 900 visitors.
- High demand: 900 or more visitors.

| Demand category | Days | Average visitors | Average lift rides | Average open lifts |
|---|---:|---:|---:|---:|
| Low | 34 | 527.56 | 2,270.53 | 7.38 |
| Medium | 62 | 732.27 | 3,307.84 | 7.44 |
| High | 25 | 1,052.92 | 4,924.24 | 7.20 |

The results show that lift rides increase as number of visitors increases. The average number of open lifts remains relatively stable across all three categories.
This analysis helps illustrate how operational activity changes with visitor demand. However, the dataset does not include maximum lift capacity, so it is not possible to see whether the resort was operating above or below its actual capacity.

## 6. Main Findings

The analysis highlights several patterns:
1. Weekends have noticeably higher visitor demand than weekdays.
2. Public holidays show higher average visitor numbers, although the number of observations is limited.
3. Moderate snowfall days have the highest average visitor numbers among the snowfall categories.
4. Lift rides increase with visitor demand, while the average number of open lifts remains relatively stable.

These findings indicates how combining operational data with external information can provide a more complete picture of visitor demand.

## 7. Limitations
The results are interpreted as an example of how the pipeline can support business analysis.
The dataset is simulated and covers only four months. Also, only four public holidays are included in the analysis. Therefore, the results show possible patterns, but they do not necessarily reflect real visitor behaviour at Jahorina.
