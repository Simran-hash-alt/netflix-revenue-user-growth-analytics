ANALYZING NETFLIX’S REVENUE & USER GROWTH THROUGH DATA VISUALIZATION.

OVERVIEW:
Evaluating Netflix's global financial trajectory from 2011–2021 and how effectively Netflix earns money from its subscribers in different parts of the world  from 2018–2020. Also how Netflix turned its content investments into Net profitability.

TECH & ARCHITECTURE:
Tech Stack-
•	Data Engineering & Cleaning: Python (pandas) in Visual Studio Code
•	Data Modeling & Analytics: PowerBI Desktop (Star Schema & DAX measures)
•	Reporting & Version Control: PowerPoint, PDF Export, and Git/GitHub
Architecture –
•	Ingested 6 raw CSV files, standardizes column names, unpivots wide regional tables into long format, calculates Profit Margin %, and result into 3 clean master CSVs.
•	Loading of CSVs into PowerBI, Connecting the 3 fact tables to two shared lookup tables (Dim_Year and Dim_Region) in a Star Schema, with a centralized _Measures table to easily calculate metrics like Regional ARPU and YoY Revenue Growth % dynamically.
•	Displaying the insights across two interactive dashboard pages (Executive Overview and Regional Breakdown).

KEY INSIGHTS & TAKEAWAYS:
Key Insights-
•	 $70.49B in content spend drove $104.1B in cumulative revenue and 192.9M subscribers.
•	Annual net profit reached $4.5B by 2020 ($10.91B cumulative) even as YoY growth rates matured due to its massive user base.
•	Regional Revenue Concentration in US & Canada (46.32%) and EMEA (31.43%) generate 77.75% of global revenue ($24.72B in 2020).
•	ARPU difference in US & Canada ($0.40 ARPU) earns more than double Asia-Pacific ($0.19 ARPU).
Strategic Takeaways-
•	 Fixed content investments scaled efficiently across a massive subscriber base, turning Netflix into a self-funding, high-margin business.
•	 High-paying users in US and Europe pay for new content, while emerging markets in Asia drive future subscriber growth.


DASHBOARD PREVIEW:
1.Executive Overview-
The KPI cards show total  net profit, total revenue, subscriber count & content spend whereas the charts show how investments into original content drove the sales,  how it matured the Netflix’s growth gradually.
2.Regional Breakdown-
Compares subscribers, revenue share, and ARPU across Netflix’s four global regions from year (2018 -2020).Includes year slicer, page navigator & cross filtering all across the page for interactivity.
file:///C:\Users\Simran\Desktop\Netflix%20analysis\assests


