-- This script contains two section -- verification section and query section.
-- First section verifies table data integrity before proceeding, while second section contains simpler but practical query cases applying unique business logic.

-- Verification section 
USE regula_db;
-- Inspect all seven tables
SHOW TABLES;
-- Check table structures
DESCRIBE product_category;
DESCRIBE manufacturer;
DESCRIBE product;
DESCRIBE regulatory_submission;
DESCRIBE regulatory_decision;
DESCRIBE safety_event;
DESCRIBE recall;
-- Verify the number of records in each table
SELECT 'product_category' AS TableName, COUNT(*) AS Records
FROM product_category UNION ALL
SELECT 'manufacturer', COUNT(*) FROM manufacturer UNION ALL
SELECT 'product', COUNT(*) FROM product UNION ALL
SELECT 'regulatory_submission', COUNT(*) FROM regulatory_submission UNION ALL
SELECT 'regulatory_decision', COUNT(*) FROM regulatory_decision UNION ALL
SELECT 'safety_event', COUNT(*) FROM safety_event UNION ALL
SELECT 'recall', COUNT(*) FROM recall;

-- Query Section
-- QUERY 01: Product and Manufacturer Directory
-- Displays products with their categories and manufacturers using INNER JOIN across three tables.
SELECT 
    p.ProductID,
    p.ProductName,
    p.BrandName,
    pc.CategoryName,
    m.ManufacturerName,
    p.ProductStatus,
    p.MarketEntryDate
FROM product p
INNER JOIN product_category pc ON p.CategoryID = pc.CategoryID
INNER JOIN manufacturer m ON p.ManufacturerID = m.ManufacturerID
ORDER BY
    m.ManufacturerName,
    p.ProductName;
    
-- QUERY 02: Pharmaceutical Product Directory
-- Retrieves prescription and nonprescription medication products using IN filtering and alphabetical sorting.
SELECT
    p.ProductID,
    p.ProductName,
    p.BrandName,
    pc.CategoryName,
    m.ManufacturerName,
    p.ProductStatus
FROM product p
INNER JOIN product_category pc
    ON p.CategoryID = pc.CategoryID
INNER JOIN manufacturer m
    ON p.ManufacturerID = m.ManufacturerID
WHERE pc.CategoryName IN (
    'Prescription Medication',
    'Over-the-Counter Medication'
)
ORDER BY
    pc.CategoryName,
    p.ProductName;

-- QUERY 03: Regulatory Submission Overview
-- Displays regulatory submissions with associated product and applicant manufacturer information using INNER JOIN.
SELECT
    rs.SubmissionID,
    rs.ApplicationNumber,
    rs.SubmissionType,
    rs.SubmissionDate,
    rs.SubmissionStatus,
    p.ProductName,
    m.ManufacturerName AS ApplicantManufacturer
FROM regulatory_submission rs
INNER JOIN product p
    ON rs.ProductID = p.ProductID
INNER JOIN manufacturer m
    ON rs.ApplicantManufacturerID = m.ManufacturerID
ORDER BY
    rs.SubmissionDate DESC,
    rs.ApplicationNumber;
    
-- QUERY 04: Submission Status Summary
-- Counts regulatory submissions by status using GROUP BY and COUNT().
SELECT
    SubmissionStatus,
    COUNT(*) AS TotalSubmissions
FROM regulatory_submission
GROUP BY SubmissionStatus
ORDER BY TotalSubmissions DESC;

-- QUERY 05: Serious Safety Event Investigation
-- Identifies products associated with serious safety events and retrieves their corresponding event details using INNER JOIN and WHERE filtering.
SELECT
    p.ProductID,
    p.ProductName,
    se.EventID,
    se.EventDate,
    se.EventType,
    se.Severity,
    se.Description,
    se.ReportSource
FROM product p
INNER JOIN safety_event se
    ON p.ProductID = se.ProductID
WHERE se.Severity = 'Serious'
ORDER BY
    se.EventDate DESC;
    
-- QUERY 06: Recall Monitoring by Classification and Status
-- Summarizes product recalls by classification and status, including product counts and recall counts using GROUP BY and aggregate functions.
SELECT
    r.RecallClass,
    r.RecallStatus,
    COUNT(r.RecallID) AS TotalRecalls,
    COUNT(DISTINCT r.ProductID) AS AffectedProducts
FROM recall r
GROUP BY
    r.RecallClass,
    r.RecallStatus
ORDER BY
    r.RecallClass,
    r.RecallStatus;
    
-- QUERY 07: Manufacturers with Multiple Products
-- Identifies manufacturers associated with multiple products using INNER JOIN, GROUP BY, COUNT(), and HAVING.
SELECT
    m.ManufacturerID,
    m.ManufacturerName,
    COUNT(p.ProductID) AS TotalProducts
FROM manufacturer m
INNER JOIN product p
    ON m.ManufacturerID = p.ManufacturerID
GROUP BY
    m.ManufacturerID,
    m.ManufacturerName
HAVING COUNT(p.ProductID) > 1
ORDER BY
    TotalProducts DESC,
    m.ManufacturerName;
    
-- QUERY 08: Regulatory Decisions by Decision Type
-- Summarizes regulatory decisions by decision type using INNER JOIN, GROUP BY, and COUNT().
SELECT
    rd.DecisionType,
    COUNT(rd.DecisionID) AS TotalDecisions
FROM regulatory_decision rd
INNER JOIN regulatory_submission rs
    ON rd.SubmissionID = rs.SubmissionID
GROUP BY
    rd.DecisionType
ORDER BY
    TotalDecisions DESC;

-- QUERY 09: Regulatory Decisions and Submission Details
-- Retrieves individual regulatory decisions with their associated application information using INNER JOIN.
SELECT
    rd.DecisionID,
    rs.ApplicationNumber,
    rs.SubmissionType,
    rs.SubmissionDate,
    rd.DecisionType,
    rd.DecisionDate,
    rd.DecisionSummary
FROM regulatory_decision rd
INNER JOIN regulatory_submission rs
    ON rd.SubmissionID = rs.SubmissionID
ORDER BY
    rd.DecisionDate DESC;
    
-- QUERY 10: Unresolved Recall Monitoring
-- Identifies unresolved product recalls with manufacturer information using INNER JOIN and WHERE filtering.
SELECT
    r.RecallID,
    p.ProductID,
    p.ProductName,
    m.ManufacturerName,
    r.RecallClass,
    r.RecallReason,
    r.RecallStatus,
    r.RecallDate
FROM recall r
INNER JOIN product p
    ON r.ProductID = p.ProductID
INNER JOIN manufacturer m
    ON p.ManufacturerID = m.ManufacturerID
WHERE r.RecallStatus <> 'Resolved'
ORDER BY
    r.RecallDate DESC;
    
    select * from regulatory_submission;

