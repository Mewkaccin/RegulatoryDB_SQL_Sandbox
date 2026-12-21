-- This script includes 5 advanced SQL queries involving LAP and window functions

-- ADVANCED QUERY 11: Products with Both Safety Events and Recalls
-- Compares safety-event and recall counts for products appearing in both tables using independently aggregated subqueries and INNER JOINs.
SELECT
    p.ProductID,
    p.ProductName,
    se.SafetyEventCount,
    r.RecallCount
FROM product p
INNER JOIN (
    SELECT
        ProductID,
        COUNT(*) AS SafetyEventCount
    FROM safety_event
    GROUP BY ProductID
) se
    ON p.ProductID = se.ProductID
INNER JOIN (
    SELECT
        ProductID,
        COUNT(*) AS RecallCount
    FROM recall
    GROUP BY ProductID
) r
    ON p.ProductID = r.ProductID
ORDER BY
    se.SafetyEventCount DESC,
    r.RecallCount DESC,
    p.ProductName;
    
-- ADVANCED QUERY 12: Time Intervals Between Safety Events
-- Displays safety events chronologically and calculates the number of days since the previous event using LAG().
SELECT
    EventID,
    ProductID,
    EventType,
    Severity,
    EventDate,
    LAG(EventDate) OVER (
        ORDER BY EventDate, EventID
    ) AS PreviousEventDate,
    DATEDIFF(
        EventDate,
        LAG(EventDate) OVER (
            ORDER BY EventDate, EventID
        )
    ) AS DaysSincePreviousEvent
FROM safety_event
ORDER BY
    EventDate,
    EventID; -- for when EventDates have a tie
    
-- ADVANCED QUERY 13: Manufacturer Submission Timeline
-- Compares consecutive regulatory submission dates for each manufacturer using LAG() and PARTITION BY.
SELECT
    m.ManufacturerID,
    m.ManufacturerName,
    rs.SubmissionID,
    rs.ApplicationNumber,
    rs.SubmissionDate,
    LAG(rs.SubmissionDate) OVER (
        PARTITION BY m.ManufacturerID
        ORDER BY rs.SubmissionDate, rs.SubmissionID
    ) AS PreviousSubmissionDate,
    DATEDIFF(
        rs.SubmissionDate,
        LAG(rs.SubmissionDate) OVER (
            PARTITION BY m.ManufacturerID
            ORDER BY rs.SubmissionDate, rs.SubmissionID
        )
    ) AS DaysSincePreviousSubmission
FROM regulatory_submission rs
INNER JOIN manufacturer m
    ON rs.ApplicantManufacturerID = m.ManufacturerID
ORDER BY
    m.ManufacturerName,
    rs.SubmissionDate;
    
-- ADVANCED QUERY 14: Safety Event Frequency by Event Type
-- Counts safety events by type and compares each count with the average event count across all types using AVG() OVER().
SELECT
    EventType,
    TotalEvents,
    ROUND(
        AVG(TotalEvents) OVER (),
        2
    ) AS AverageEventsPerType
FROM (
    SELECT
        EventType,
        COUNT(*) AS TotalEvents
    FROM safety_event
    GROUP BY EventType
) AS EventTypeCounts
ORDER BY
    TotalEvents DESC,
    EventType;
    
-- ADVANCED QUERY 15: OLAP Recall Summary
-- Summarizes recall counts by classification and status, including subtotals and a grand total using WITH ROLLUP.
SELECT
    IF(
        GROUPING(RecallClass) = 1,
        'ALL CLASSES',
        RecallClass
    ) AS RecallClass,
    IF(
        GROUPING(RecallStatus) = 1,
        'ALL STATUSES',
        RecallStatus
    ) AS RecallStatus,

    COUNT(*) AS TotalRecalls
FROM recall
GROUP BY
    RecallClass,
    RecallStatus
WITH ROLLUP;

