-- Some of the most commonly accessed RegulaDB database features are stored in three different views below
-- View 1: Submission overview
-- Purpose: show submission details alongside product and applicant-manufacturer names.
USE regula_db;
CREATE OR REPLACE VIEW vw_regulatory_submission_overview AS
SELECT
    rs.SubmissionID,
    rs.ApplicationNumber,
    rs.SubmissionType,
    rs.SubmissionDate,
    rs.SubmissionStatus,
    rs.ReferenceNumber,
    p.ProductID,
    p.ProductName,
    m.ManufacturerName AS ApplicantManufacturer
FROM regulatory_submission AS rs
JOIN product AS p
    ON rs.ProductID = p.ProductID
JOIN manufacturer AS m
    ON rs.ApplicantManufacturerID = m.ManufacturerID;
    
-- View 2: Product safety overview
-- Purpose: summarize the number of reported safety events and recalls for each product.
 CREATE OR REPLACE VIEW vw_product_safety_overview AS
SELECT
    p.ProductID,
    p.ProductName,
    COALESCE(se.EventCount, 0) AS SafetyEventCount,
    COALESCE(r.RecallCount, 0) AS RecallCount
FROM product AS p
LEFT JOIN (
    SELECT ProductID, COUNT(*) AS EventCount
    FROM safety_event
    GROUP BY ProductID
) AS se
    ON p.ProductID = se.ProductID
LEFT JOIN (
    SELECT ProductID, COUNT(*) AS RecallCount
    FROM recall
    GROUP BY ProductID
) AS r
    ON p.ProductID = r.ProductID;

-- View 3: Recall monitoring
-- Purpose: provide a convenient report of recalls, associated products, and manufacturers.
CREATE OR REPLACE VIEW vw_recall_monitoring AS
SELECT
    r.RecallID,
    r.ProductID,
    p.ProductName,
    m.ManufacturerName,
    r.RecallDate,
    r.RecallClass,
    r.RecallReason,
    r.RecallStatus,
    r.ResolutionDate
FROM recall AS r
JOIN product AS p
    ON r.ProductID = p.ProductID
JOIN manufacturer AS m
    ON p.ManufacturerID = m.ManufacturerID;
