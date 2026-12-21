USE regula_db;

SHOW INDEX FROM regulatory_submission;
SHOW INDEX FROM safety_event;
SHOW INDEX FROM recall;

EXPLAIN
SELECT EventID, ProductID, EventDate, EventType
FROM safety_event
WHERE ProductID = 1
  AND EventDate >= '2025-01-01';