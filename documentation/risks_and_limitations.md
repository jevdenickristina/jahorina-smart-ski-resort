# Risks and Limitations

## 1. Limitations of the Data

The operational data used in this project is synthetic, meaning it was created for demonstration purposes and does not represent real visitor numbers from Jahorina Ski Resort. The dataset also covers only four months, from 01.12.20250. to 31.03.2026.
The public holiday analysis is based on only four holiday dates, so the results should be interpreted carefully. More real data over a longer period would make the analysis more reliable.

## 2. Technical Limitations

The pipeline was tested using a relatively small amount of data. If the resort started uploading much larger files, the system might need further improvements.
The pipeline also depends on external APIs for weather and public holiday data. If these services are unavailable or return incomplete data, some information may be missing from the final dataset.

## 3. Possible Improvements

In the future, the project could be improved by:
- Using real operational data provided by the ski resort.
- Collecting data over several winter seasons.
- Adding more data sources, such as snow conditions or lift maintenance information.
- Adding more advanced analysis to help predict visitor demand.

## 4. Conclusion

Although the project has some limitations, it demonstrates how AWS services can be used to collect data from different sources, combine it automatically and prepare it for analysis. With real resort data and further development, the solution could become a useful tool for supporting daily planning and decision-making.
