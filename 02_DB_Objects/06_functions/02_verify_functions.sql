-- this is verify the functions we created
USE regula_db;
SHOW FUNCTION STATUS
WHERE Db = 'regula_db';
SELECT
    ProductID,
    ProductName,
    fn_count_product_events(ProductID) AS SafetyEventCount,
    fn_count_product_recalls(ProductID) AS RecallCount
FROM product
ORDER BY ProductID;