-- Average price per hour
SELECT Hour, AVG(UnitPrice) as avg_price
FROM transactions
GROUP BY Hour;

-- High quantity transactions
SELECT *
FROM transactions
WHERE Quantity > 40;

-- Cluster distribution
SELECT Cluster, COUNT(*) as count
FROM transactions
GROUP BY Cluster;

-- =====================================
-- 4. Peak Shopping Hours
-- =====================================

SELECT
    Hour,
    COUNT(*) AS TotalOrders
FROM transactions
GROUP BY Hour
ORDER BY TotalOrders DESC
LIMIT 5;


-- =====================================
-- 5. Top 10 Highest Quantity Transactions
-- =====================================

SELECT
    Quantity,
    UnitPrice,
    Cluster
FROM transactions
ORDER BY Quantity DESC
LIMIT 10;

-- =====================================
-- 6. Transactions Per Hour
-- =====================================

SELECT
    Hour,
    COUNT(*) AS Transactions
FROM transactions
GROUP BY Hour
ORDER BY Hour;