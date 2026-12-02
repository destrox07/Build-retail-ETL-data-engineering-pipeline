-- 1. Total records
SELECT COUNT(*) AS total_records
FROM sales;

-- 2. Duplicate transactions
SELECT transaction_id, COUNT(*) AS occurrences
FROM sales
GROUP BY transaction_id
HAVING COUNT(*) > 1;

-- 3. Missing values
SELECT COUNT(*) AS invalid_records
FROM sales
WHERE transaction_id IS NULL
   OR date IS NULL
   OR product IS NULL
   OR category IS NULL
   OR quantity IS NULL
   OR unit_price IS NULL;

-- 4. Invalid prices and quantities
SELECT *
FROM sales
WHERE quantity <= 0
   OR unit_price <= 0;
