-- This is to verify the two temporary tables we created, notice that in MySQL temporary tables are session-sensitive
USE regula_db;
-- temp table 1
SELECT COUNT(*) AS ProductSummaryRows
FROM tmp_product_safety_summary;
-- temp table 2
SELECT COUNT(*) AS StatusSummaryRows
FROM tmp_submission_status_summary;
SHOW TABLES;