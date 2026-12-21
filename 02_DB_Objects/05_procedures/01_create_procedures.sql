-- this is to setup reusable workflows that return result sets
USE regula_db;
-- Procedure 1: Retrieve product history
-- this procedure returns a product's identity, submissions, decisions, safety events, and recalls. To avoid creating an enormous multiplied join, it returns separate result sets.
DROP PROCEDURE IF EXISTS sp_get_product_history;
DELIMITER $$
CREATE PROCEDURE sp_get_product_history(
    IN p_ProductID INT UNSIGNED
)
BEGIN
    -- Result set 1: product identity
    SELECT
        ProductID,
        ProductName,
        BrandName,
        ProductStatus,
        MarketEntryDate
    FROM product
    WHERE ProductID = p_ProductID;

    -- Result set 2: regulatory submissions and decisions
    SELECT
        rs.SubmissionID,
        rs.ApplicationNumber,
        rs.SubmissionType,
        rs.SubmissionDate,
        rs.SubmissionStatus,
        rd.DecisionType,
        rd.DecisionDate
    FROM regulatory_submission AS rs
    LEFT JOIN regulatory_decision AS rd
        ON rs.SubmissionID = rd.SubmissionID
    WHERE rs.ProductID = p_ProductID
    ORDER BY rs.SubmissionDate;

    -- Result set 3: safety events
    SELECT
        EventID,
        EventDate,
        EventType,
        Severity,
        Description
    FROM safety_event
    WHERE ProductID = p_ProductID
    ORDER BY EventDate DESC;

    -- Result set 4: recalls
    SELECT
        RecallID,
        RecallDate,
        RecallClass,
        RecallStatus,
        ResolutionDate
    FROM recall
    WHERE ProductID = p_ProductID
    ORDER BY RecallDate DESC;
END$$
DELIMITER ;

-- Procedure 2: Retrieve a recall-status report
DROP PROCEDURE IF EXISTS sp_get_recalls_by_status;
DELIMITER $$
CREATE PROCEDURE sp_get_recalls_by_status(
    IN p_RecallStatus VARCHAR(45)
)
BEGIN
    SELECT
        RecallID,
        ProductID,
        ProductName,
        ManufacturerName,
        RecallDate,
        RecallClass,
        RecallReason,
        RecallStatus,
        ResolutionDate
    FROM vw_recall_monitoring
    WHERE RecallStatus = p_RecallStatus
    ORDER BY RecallDate DESC;
END$$
DELIMITER ;