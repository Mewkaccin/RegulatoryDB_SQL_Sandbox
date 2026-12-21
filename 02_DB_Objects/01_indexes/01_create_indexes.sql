USE regula_db;

-- 1. Find submissions by application number.
CREATE INDEX idx_regulatory_submission_application
    ON regulatory_submission (ApplicationNumber);

-- 2. Retrieve a product's safety events by date.
CREATE INDEX idx_safety_event_product_date
    ON safety_event (ProductID, EventDate);

-- 3. Retrieve a product's recall history by date.
CREATE INDEX idx_recall_product_date
    ON recall (ProductID, RecallDate);

-- 4. Find recalls by status and date.
CREATE INDEX idx_recall_status_date
    ON recall (RecallStatus, RecallDate);

-- 5. Retrieve a product's submissions by submission date.
CREATE INDEX idx_regulatory_submission_product_date
    ON regulatory_submission (ProductID, SubmissionDate);