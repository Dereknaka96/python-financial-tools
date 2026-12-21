-- ============================================================
-- Week 18: Basic SQL on the business_platform database
-- Table: companies (id, name, city, revenue, debt)
-- Figures in thousands of euros
-- ⚠️ Don't run the whole file at once (Alt + X): it would repeat
--    the INSERTs, UPDATE and DELETE. Run one query at a time
--    with Ctrl + Enter.
-- ============================================================


-- ------------------------------------------------------------
-- 1. CREATE: insert companies (INSERT)
-- ------------------------------------------------------------

-- 1a. Insert one company
INSERT INTO companies (name, city, revenue, debt)
VALUES ('Alfa SL', 'Madrid', 1000, 300);

-- 1b. Insert 18 companies at once
INSERT INTO companies (name, city, revenue, debt)
VALUES
    ('Beta SA',            'Barcelona', 2500, 900),
    ('Gamma SL',           'Valencia',  800,  950),
    ('Delta Foods',        'Sevilla',   1500, 400),
    ('Épsilon Tech',       'Madrid',    3200, 500),
    ('Zeta Logística',     'Bilbao',    1200, 1100),
    ('Eta Energía',        'Madrid',    5000, 3500),
    ('Theta Retail',       'Barcelona', 950,  200),
    ('Iota Salud',         'Málaga',    600,  700),
    ('Kappa Construcción', 'Valencia',  2100, 2400),
    ('Lambda Software',    'Madrid',    1800, 150),
    ('Mu Textil',          'Zaragoza',  700,  650),
    ('Nu Viajes',          'Málaga',    1100, 300),
    ('Xi Agro',            'Sevilla',   900,  1000),
    ('Ómicron Media',      'Barcelona', 1300, 450),
    ('Pi Inmobiliaria',    'Madrid',    4000, 3800),
    ('Rho Seguros',        'Bilbao',    2700, 600),
    ('Sigma Moda',         'Valencia',  1600, 800),
    ('Tau Farma',          'Zaragoza',  3000, 1200);


-- ------------------------------------------------------------
-- 2. READ: see the whole table (SELECT)
-- ------------------------------------------------------------

-- 2a. All the companies, sorted by id
--     (a database guarantees no order unless you ask for one)
SELECT * FROM companies
ORDER BY id;


-- ------------------------------------------------------------
-- 3. DELETE: remove records (DELETE)
-- ------------------------------------------------------------

-- 3a. Delete the 4 duplicate Alfa SL rows, keeping id 1
--     ⚠️ Never DELETE without WHERE: it would delete every row
DELETE FROM companies
WHERE id > 1;


-- ------------------------------------------------------------
-- 4. UPDATE: correct information (UPDATE)
-- ------------------------------------------------------------

-- 4a. Derek's company: the city was Lima, corrected to Madrid
UPDATE companies
SET city = 'Madrid'
WHERE id = 6;

-- 4b. Gamma SL renegotiated its debt: 950 -> 700
--     ⚠️ Never UPDATE without WHERE: it would change every row
UPDATE companies
SET debt = 700
WHERE id = 8;

-- 4c. Check the correction
SELECT * FROM companies
WHERE id = 8;S


-- ------------------------------------------------------------
-- 5. FILTER: companies that meet a condition (WHERE)
-- ------------------------------------------------------------

-- 5a. Companies in Madrid (text in single quotes) -> 6
SELECT * FROM companies
WHERE city = 'Madrid';

-- 5b. Companies with debt above 1,000 (number without quotes) -> 5
SELECT * FROM companies
WHERE debt > 1000;

-- 5c. Debt of 1,000 or more: the limit (Xi Agro, exactly 1,000, gets in) -> 6
SELECT * FROM companies
WHERE debt >= 1000;

-- 5d. AND: in Madrid AND with debt of 1,000 or more (stricter filter) -> 2
SELECT * FROM companies
WHERE city = 'Madrid' AND debt >= 1000;

-- 5e. OR: in Bilbao OR in Sevilla (wider filter) -> 4
SELECT * FROM companies
WHERE city = 'Bilbao' OR city = 'Sevilla';


-- ------------------------------------------------------------
-- 6. SORT AND LIMIT: rankings (ORDER BY + LIMIT)
-- ------------------------------------------------------------

-- 6a. All the companies, from highest to lowest debt
SELECT * FROM companies
ORDER BY debt DESC;

-- 6b. Podium: the 3 most indebted companies
SELECT * FROM companies
ORDER BY debt DESC
LIMIT 3;

-- 6c. The 2 companies with the highest revenue
SELECT * FROM companies
ORDER BY revenue DESC
LIMIT 2;


-- ------------------------------------------------------------
-- 7. SPECIFIC COLUMNS AND NO REPEATS (SELECT columns, DISTINCT)
-- ------------------------------------------------------------

-- 7a. Committee summary: name and city of companies with revenue below 1,000 -> 5
--     (you can sort by a column you don't show)
SELECT name, city FROM companies
WHERE revenue < 1000
ORDER BY revenue DESC;

-- 7b. In which cities do we have clients? Each one only once -> 7
SELECT DISTINCT city FROM companies
ORDER BY city;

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


-- ------------------------------------