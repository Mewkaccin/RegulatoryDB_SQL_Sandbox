-- This is to verify the three views created
USE regula_db;
-- view 1
SELECT *
FROM vw_regulatory_submission_overview
ORDER BY SubmissionID;
-- view 2
SELECT *
FROM vw_product_safety_overview
ORDER BY SafetyEventCount DESC, ProductID;
-- view 3
SELECT *
FROM vw_recall_monitoring
ORDER BY RecallDate DESC;