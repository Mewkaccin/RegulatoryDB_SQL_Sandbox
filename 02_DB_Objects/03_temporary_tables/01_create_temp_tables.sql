-- this is to create two temporary tables for two of the some of the most commonly accessed features, notice that temporary tables are session-sensitive
USE regula_db;
-- temporary table 1: Product safety summary
DROP TEMPORARY TABLE IF EXISTS tmp_product_safety_summary;
CREATE TEMPORARY TABLE tmp_product_safety_summary AS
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
SELECT *
FROM tmp_product_safety_summary
ORDER BY SafetyEventCount DESC, ProductID;

-- temporary table 2: Submission status summary
DROP TEMPORARY TABLE IF EXISTS tmp_submission_status_summary;
CREATE TEMPORARY TABLE tmp_submission_status_summary AS
SELECT
    SubmissionStatus,
    COUNT(*) AS SubmissionCount
FROM regulatory_submission
GROUP BY SubmissionStatus;
SELECT *
FROM tmp_submission_status_summary
ORDER BY SubmissionCount DESC;