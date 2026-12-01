-- Cheapest price found so far
SELECT airline, price FROM price_checks
ORDER BY price LIMIT 1;

-- Checks, cheapest and average price per airline
SELECT airline, COUNT(*) AS checks, MIN(price) AS cheapest, ROUND(AVG(price), 2) AS average 
FROM price_checks
GROUP BY airline
ORDER BY average;

-- Checks, cheapest and average price lower than $800 per airline
SELECT airline, COUNT(*) AS checks, MIN(price) AS cheapest, ROUND(AVG(price), 2) AS average 
FROM price_checks
GROUP BY airline HAVING AVG(price) < 800
ORDER BY average;

-- Cheapest airline on average
SELECT airline, ROUND(AVG(price), 2) AS average
FROM price_checks
GROUP BY airline
ORDER BY average
LIMIT 1;

-- Cheapest price per day (price trend)
SELECT DATE(checked_at) AS day, MIN(price) AS cheapest
FROM price_checks
GROUP BY DATE(checked_at)
ORDER BY day;

