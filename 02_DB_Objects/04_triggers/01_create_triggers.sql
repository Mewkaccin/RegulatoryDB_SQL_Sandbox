-- this trigger happens upong changes happen to a status of an application, to update both its regulatory_submission and regulatory_decision status accordingly
USE regula_db;
DROP TRIGGER IF EXISTS trg_decision_after_insert_sync_status;
DELIMITER $$
CREATE TRIGGER trg_decision_after_insert_sync_status
AFTER INSERT ON regulatory_decision
FOR EACH ROW
BEGIN
    UPDATE regulatory_submission
    SET SubmissionStatus =
        CASE NEW.DecisionType
            WHEN 'Accepted' THEN 'Completed'
            WHEN 'Cleared'  THEN 'Completed'
            WHEN 'Pending'  THEN 'Under Review'
            WHEN 'Closed'   THEN 'Closed'
            ELSE SubmissionStatus
        END
    WHERE SubmissionID = NEW.SubmissionID;
END$$
DELIMITER ;

-- this trigger is to verify if date conflicts exist
DROP TRIGGER IF EXISTS trg_recall_before_insert_validate_dates;
DELIMITER $$
CREATE TRIGGER trg_recall_before_insert_validate_dates
BEFORE INSERT ON recall
FOR EACH ROW
BEGIN
    IF NEW.ResolutionDate IS NOT NULL
       AND NEW.ResolutionDate < NEW.RecallDate THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT =
                'ResolutionDate cannot precede RecallDate';
    END IF;
END$$
DELIMITER ;
