-- functions are reusable calculations that return the specific calculated results that are useful
USE regula_db;
-- Function 1: Count safety events for a product
DROP FUNCTION IF EXISTS fn_count_product_events;
DELIMITER $$
CREATE FUNCTION fn_count_product_events(
    p_ProductID INT UNSIGNED
)
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE v_EventCount INT DEFAULT 0;

    SELECT COUNT(*)
    INTO v_EventCount
    FROM safety_event
    WHERE ProductID = p_ProductID;

    RETURN v_EventCount;
END$$
DELIMITER ;

-- Function 2: Count recalls for a product
DROP FUNCTION IF EXISTS fn_count_product_recalls;
DELIMITER $$
CREATE FUNCTION fn_count_product_recalls(
    p_ProductID INT UNSIGNED
)
RETURNS INT
READS SQL DATA
BEGIN
    DECLARE v_RecallCount INT DEFAULT 0;

    SELECT COUNT(*)
    INTO v_RecallCount
    FROM recall
    WHERE ProductID = p_ProductID;

    RETURN v_RecallCount;
END$$
DELIMITER ; 