-- ============================================================
-- Week 19: Intermediate SQL and relational database
-- Database: business_platform
-- Tables: sectors (7) <- companies (20) <- transactions (19)
-- ⚠️ Run one query at a time with Ctrl + Enter (never Alt + X)
-- ============================================================


-- ------------------------------------------------------------
-- 1. SUMMARISE: aggregate functions
-- ------------------------------------------------------------

-- 1a. How many companies are there? -> 20
SELECT COUNT(*) FROM companies;

-- 1b. Total debt of the portfolio -> 19,750
SELECT SUM(debt) FROM companies;

-- 1c. Average revenue -> 1,872.5
SELECT AVG(revenue) FROM companies;


-- ------------------------------------------------------------
-- 2. GROUP: GROUP BY, AS, ROUND and HAVING
-- ------------------------------------------------------------

-- 2a. Total debt per city (Madrid first, 8,350)
SELECT city, SUM(debt) AS total_debt
FROM companies
GROUP BY city
ORDER BY total_debt DESC;

-- 2b. Number of companies per city
SELECT city, COUNT(*) AS num_companies
FROM companies
GROUP BY city;

-- 2c. Average revenue per city, rounded to 1 decimal (Madrid first, 2,750)
SELECT city, ROUND(AVG(revenue), 1) AS avg_revenue
FROM companies
GROUP BY city
ORDER BY avg_revenue DESC;

-- 2d. HAVING: cities with more than 2 companies -> Madrid, Barcelona, Valencia
--     WHERE filters rows (each company) BEFORE grouping;
--     HAVING filters groups (each pile) AFTER calculating the totals
SELECT city, COUNT(*) AS num_companies
FROM companies
GROUP BY city
HAVING COUNT(*) > 2;

-- 2e. Cities with total revenue above 5,000 -> only Madrid
SELECT city, SUM(revenue) AS total_revenue
FROM companies
GROUP BY city
HAVING SUM(revenue) > 5000;

-- 2f. Cities with average debt below 500 -> empty result
--     (Málaga is exactly 500: an empty result is not an error)
SELECT city, AVG(debt) AS avg_debt
FROM companies
GROUP BY city
HAVING AVG(debt) < 500;


-- ------------------------------------------------------------
-- 3. SECTORS TABLE: the official catalogue
-- ------------------------------------------------------------

-- 3a. Create the catalogue (UNIQUE: a sector can't appear twice)
CREATE TABLE sectors (
    id   SERIAL PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

-- 3b. Fill in the 7 sectors
INSERT INTO sectors (name)
VALUES
    ('Technology'),
    ('Energy'),
    ('Retail'),
    ('Real Estate'),
    ('Health'),
    ('Industry'),
    ('Services');

-- 3c. Add the name tag to companies (foreign key)
--     REFERENCES: the sector must exist in sectors
ALTER TABLE companies
ADD COLUMN sector_id INTEGER REFERENCES sectors(id);

-- 3d. Assign each company its sector (IN = "any of these")
UPDATE companies SET sector_id = 1 WHERE id IN (10, 16, 20);          -- Technology
UPDATE companies SET sector_id = 2 WHERE id IN (12);                  -- Energy
UPDATE companies SET sector_id = 3 WHERE id IN (13, 17, 23);          -- Retail
UPDATE companies SET sector_id = 4 WHERE id IN (15, 21);              -- Real Estate
UPDATE companies SET sector_id = 5 WHERE id IN (14, 24);              -- Health
UPDATE companies SET sector_id = 6 WHERE id IN (9, 11, 19);           -- Industry
UPDATE companies SET sector_id = 7 WHERE id IN (1, 6, 7, 8, 18, 22);  -- Services

-- 3e. Check that no company is left without a sector -> 0 rows
--     (IS NULL, never = NULL)
SELECT * FROM companies
WHERE sector_id IS NULL;


-- ------------------------------------------------------------
-- 4. JOIN: relate tables (SQL's VLOOKUP)
-- ------------------------------------------------------------

-- 4a. Each company with its sector name (c and s are table nicknames)
--     JOIN doesn't change the tables: it builds a temporary report
SELECT c.name AS company,
       s.name AS sector
FROM companies c
JOIN sectors s ON c.sector_id = s.id;

-- 4b. Total revenue per sector -> Services first (9,600);
--     Industry and Health tied (3,600)
SELECT s.name AS sector, SUM(c.revenue) AS total_revenue
FROM companies c
JOIN sectors s ON c.sector_id = s.id
GROUP BY s.name
ORDER BY total_revenue DESC;


-- ------------------------------------------------------------
-- 5. TRANSACTIONS TABLE: each company's operations
-- ------------------------------------------------------------

-- 5a. Create the table (company_id = name tag pointing to companies)
CREATE TABLE transactions (
    id               SERIAL PRIMARY KEY,
    company_id       INTEGER NOT NULL REFERENCES companies(id),
    transaction_type TEXT NOT NULL,
    amount           NUMERIC NOT NULL,
    transaction_date DATE NOT NULL
);

-- 5b. Insert 19 operations (dates as 'YYYY-MM-DD')
INSERT INTO transactions (company_id, transaction_type, amount, transaction_date)
VALUES
    (7,  'disbursement', 500,  '2026-01-15'),
    (7,  'interest',     25,   '2026-06-30'),
    (7,  'repayment',    100,  '2026-06-30'),
    (10, 'disbursement', 300,  '2026-02-01'),
    (10, 'interest',     15,   '2026-07-31'),
    (12, 'disbursement', 1500, '2026-03-10'),
    (12, 'interest',     90,   '2026-09-10'),
    (12, 'repayment',    300,  '2026-09-10'),
    (15, 'disbursement', 800,  '2026-01-20'),
    (15, 'interest',     56,   '2026-07-20'),
    (21, 'disbursement', 2000, '2026-04-05'),
    (21, 'interest',     140,  '2026-10-05'),
    (16, 'disbursement', 200,  '2026-05-12'),
    (16, 'interest',     10,   '2026-11-12'),
    (16, 'repayment',    200,  '2026-11-12'),
    (24, 'disbursement', 600,  '2026-02-28'),
    (24, 'interest',     36,   '2026-08-28'),
    (6,  'disbursement', 100,  '2026-06-01'),
    (6,  'interest',     4,    '2026-12-01');

-- 5c. How many different companies have operations? -> 8
SELECT COUNT(DISTINCT company_id) FROM transactions;


-- ------------------------------------------------------------
-- 6. RELATE COMPANIES TO OPERATIONS AND ANALYSE PROFITABILITY
-- ------------------------------------------------------------

-- 6a. Each operation with its company name, in date order
SELECT c.name AS company,
       t.transaction_type,
       t.amount,
       t.transaction_date
FROM transactions t
JOIN companies c ON t.company_id = c.id
ORDER BY t.transaction_date;

-- 6b. Profitability: interest paid by each company -> Pi Inmobiliaria first (140)
--     (it's also the most indebted company: risk-return trade-off)
SELECT c.name AS company, SUM(t.amount) AS total_interest
FROM transactions t
JOIN companies c ON t.company_id = c.id
WHERE t.transaction_type = 'interest'
GROUP BY c.name
ORDER BY total_interest DESC;


-- ------------------------------------------------------------
-- 7. LEFT JOIN: find who is missing
-- ------------------------------------------------------------

-- 7a. All companies, with or without operations -> 31 rows
--     (NULL where a company has no operations)
SELECT c.name AS company, t.transaction_type, t.amount
FROM companies c
LEFT JOIN transactions t ON t.company_id = c.id
ORDER BY c.name;

-- 7b. Inactive clients: companies with no operations -> 12
SELECT c.name AS company
FROM companies c
LEFT JOIN transactions t ON t.company_id = c.id
WHERE t.transaction_type IS NULL
ORDER BY c.name;


-- ------------------------------------------------------------
-- 8. SUBQUERIES: a question inside another question
-- ------------------------------------------------------------

-- 8a. Companies with more debt than the average (987.5) -> 6
SELECT name, debt
FROM companies
WHERE debt > (SELECT AVG(debt) FROM companies)
ORDER BY debt DESC;

-- 8b. Companies with more revenue than the average (1,872.5) -> 7
SELECT name, revenue
FROM companies
WHERE revenue > (SELECT AVG(revenue) FROM companies)
ORDER BY revenue DESC;