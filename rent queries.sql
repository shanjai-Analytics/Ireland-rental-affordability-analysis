create database ireland_rent;
use ireland_rent;
select * from ireland_rent_complete limit 10;

SELECT Year, COUNT(DISTINCT County) AS Unaffordable_Counties
FROM ireland_rent_complete
WHERE Affordability_Status = 'Unaffordable'
GROUP BY Year
ORDER BY Year;

SELECT Year, COUNT(DISTINCT County) AS affordable_Counties
from ireland_rent_complete
where affordability_status = 'affordable'
group by year
order by year;

SELECT County, ROUND(AVG(Monthly_Rent), 2) AS Avg_Monthly_Rent
FROM ireland_rent_complete
WHERE Year = 2024
GROUP BY County
ORDER BY Avg_Monthly_Rent DESC
LIMIT 5;

SELECT County, ROUND(AVG(Monthly_Rent), 2) AS Avg_Monthly_Rent
FROM ireland_rent_complete
WHERE Year = 2024
GROUP BY County
ORDER BY Avg_Monthly_Rent asc
LIMIT 5;

SELECT County, 
       ROUND(AVG(Affordability_pct), 2) AS Avg_Affordability,
       CASE 
           WHEN AVG(Affordability_pct) > 30 THEN 'Unaffordable'
           ELSE 'Affordable'
       END AS Status
FROM ireland_rent_complete
WHERE Year = 2024
GROUP BY County
ORDER BY Avg_Affordability DESC;

SELECT `Number of Bedrooms`, 
       ROUND(AVG(Affordability_pct), 2) AS Avg_Affordability
FROM ireland_rent_complete
WHERE Year = 2024
GROUP BY `Number of Bedrooms`
ORDER BY Avg_Affordability DESC;
