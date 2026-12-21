-- verification of tables created
USE regula_db;
-- 1. Verify that all seven tables exist
SHOW TABLES;
-- 2. Inspect the structure of each table
DESCRIBE product_category;
DESCRIBE manufacturer;
DESCRIBE product;
DESCRIBE regulatory_submission;
DESCRIBE regulatory_decision;
DESCRIBE safety_event;
DESCRIBE recall;
-- 3. Count records in each table
SELECT 'product_category' AS TableName, COUNT(*) AS RecordCount
FROM product_category
UNION ALL
SELECT 'manufacturer', COUNT(*) FROM manufacturer
UNION ALL
SELECT 'product', COUNT(*) FROM product
UNION ALL
SELECT 'regulatory_submission', COUNT(*) FROM regulatory_submission
UNION ALL
SELECT 'regulatory_decision', COUNT(*) FROM regulatory_decision
UNION ALL
SELECT 'safety_event', COUNT(*) FROM safety_event
UNION ALL
SELECT 'recall', COUNT(*) FROM recall;
-- 4. Verify the storage engine and table defaults
SELECT
    TABLE_NAME,
    ENGINE,
    TABLE_COLLATION
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_SCHEMA = 'regula_db'
  AND TABLE_TYPE = 'BASE TABLE'
ORDER BY TABLE_NAME;
-- 5. Verify primary keys, foreign keys, and indexes
SHOW INDEX FROM product_category;
SHOW INDEX FROM manufacturer;
SHOW INDEX FROM product;
SHOW INDEX FROM regulatory_submission;
SHOW INDEX FROM regulatory_decision;
SHOW INDEX FROM safety_event;
SHOW INDEX FROM recall;
