# GenAI Prompt – Synthetic Resort Operational Data

The following prompt was used to define the requirements for generating the synthetic operational dataset for the project.

## Original Prompt

Create a realistic synthetic daily operational dataset for Jahorina Ski Resort in Bosnia and Herzegovina, covering the period from 01.12.2025 to 31.03.2026. Generate exactly 121 daily observations, with one row per day.

Include the following columns:
- `date`
- `visitors`
- `ski_passes`
- `lift_rides`
- `open_lifts`

Follow realistic ski resort patterns:
- The number of visitors should generally be higher during weekends and peak winter travel periods.
- Visitor numbers should vary according to seasonal patterns.
- Lift rides should be positively related to visitor numbers.
- Ski passes sold should also be related to visitor numbers.
- The number of open lifts should vary with simulated operational conditions.
- Include realistic daily variation and occasional low-demand days.
- There should be no missing dates, duplicate dates or negative values.
- Make the relationships between variables realistic.

Return the dataset as a CSV file.

## How the Prompt Was Used

This prompt was used to define the requirements for the synthetic daily operational data. The dataset was simulated for demonstration purposes and does not represent actual historical visitor statistics from Jahorina Ski Resort.
