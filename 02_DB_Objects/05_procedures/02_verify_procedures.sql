-- this is to verify the procedures using example parameters
USE regula_db;
SHOW PROCEDURE STATUS
WHERE Db = 'regula_db';

-- Replace 1 with an existing ProductID.
CALL sp_get_product_history(1);

-- Use a status that actually occurs in mock data.
CALL sp_get_recalls_by_status('Open');