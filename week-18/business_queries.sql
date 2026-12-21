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
