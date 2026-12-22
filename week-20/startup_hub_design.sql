-- ============================================================
-- Week 20: StartupHub database design
-- Tables created in order: parents before children
-- ============================================================

-- 1️⃣ Users: everyone who registers (founders, mentors, experts)
CREATE TABLE users (
    id         SERIAL PRIMARY KEY,
    name       TEXT NOT NULL,
    email      TEXT NOT NULL UNIQUE,           -- 🕴️ mandatory and never repeated
    created_at DATE NOT NULL DEFAULT CURRENT_DATE  -- 🕴️ today's date if not given
);

-- 2️⃣ Companies: the startups
CREATE TABLE companies (
    id       SERIAL PRIMARY KEY,
    name     TEXT NOT NULL,
    location TEXT,
    industry TEXT
);

-- 3️⃣ Founders: the BRIDGE between users and companies (N ↔ N)
CREATE TABLE company_founders (
    id         SERIAL PRIMARY KEY,
    user_id    INTEGER NOT NULL REFERENCES users(id),      -- 🏷️ name tag 1
    company_id INTEGER NOT NULL REFERENCES companies(id),  -- 🏷️ name tag 2
    role       TEXT,                                       -- e.g. CEO, CTO
    equity_pct NUMERIC CHECK (equity_pct > 0 AND equity_pct <= 100),  -- 🕴️ between 0 and 100
    UNIQUE (user_id, company_id)       -- 🕴️ the same person can't be a founder of the same company twice
);

-- 4️⃣ Problems: published by companies (1 → N)
CREATE TABLE problems (
    id          SERIAL PRIMARY KEY,
    company_id  INTEGER NOT NULL REFERENCES companies(id),  -- 🏷️
    title       TEXT NOT NULL,
    description TEXT,
    category    TEXT,                                       -- e.g. 'financial', 'technological'
    status      TEXT NOT NULL DEFAULT 'open'
                CHECK (status IN ('open', 'solved'))        -- 🕴️ only these two values
);

-- 5️⃣ Solutions: written by a user, for a problem (1 → N on both sides)
CREATE TABLE solutions (
    id         SERIAL PRIMARY KEY,
    problem_id INTEGER NOT NULL REFERENCES problems(id),    -- 🏷️
    user_id    INTEGER NOT NULL REFERENCES users(id),       -- 🏷️
    message    TEXT NOT NULL,
    created_at DATE NOT NULL DEFAULT CURRENT_DATE
);

-- 📓 Indexes: the FKs, used in every JOIN
CREATE INDEX idx_problems_company   ON problems(company_id);
CREATE INDEX idx_solutions_problem  ON solutions(problem_id);
CREATE INDEX idx_solutions_user     ON solutions(user_id);