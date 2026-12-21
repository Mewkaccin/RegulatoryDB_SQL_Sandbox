# this is a dictionary of queries that can be used in the application. Each query has a description and the SQL code to execute it. 
# The queries are organized into categories for easier navigation.

                    SELECT p.ProductID, p.productName, 'Safety Event' AS RecordType
                    FROM product p
                    JOIN safety_event s ON p.ProductID = s.ProductID

                    UNION

                    SELECT p.ProductID, p.productName, 'Recall' AS RecordType
                    FROM product p
                    JOIN recall r ON p.ProductID = r.ProductID

                    ORDER BY ProductID, RecordType;
                
                    SELECT p.ProductID, p.productName
                    FROM product p
                    JOIN safety_event s ON p.ProductID = s.ProductID
                    
					INTERSECT
                    
                    SELECT p.ProductID, p.productName
                    FROM product p
                    JOIN recall r ON p.ProductID = r.ProductID;


                    SELECT ProductID, productName
                    FROM product
                    WHERE ProductID IN (
                        SELECT ProductID
                        FROM recall
                        WHERE RecallStatus = 'Open'
                    )
                    ORDER BY ProductID;
                
                    SELECT
                        m.ManufacturerID,
                        m.ManufacturerName,
                        COUNT(p.ProductID) AS ProductCount
                    FROM manufacturer m
                    LEFT JOIN product p
                        ON m.ManufacturerID = p.ManufacturerID
                    GROUP BY m.ManufacturerID, m.ManufacturerName;
                
                SELECT
                    ManufacturerID,
                    ManufacturerName,
                    ProductCount
                FROM manufacturer_counts
                WHERE ProductCount > (
                    SELECT AVG(ProductCount)
                    FROM manufacturer_counts
                )
                ORDER BY ProductCount DESC;
				WITH
                            safety_summary AS (
                                SELECT ProductID, COUNT(*) AS SafetyEventCount
                                FROM safety_event
                                GROUP BY ProductID
                            ),
                            recall_summary AS (
                                SELECT ProductID, COUNT(*) AS RecallCount
                                FROM recall
                                GROUP BY ProductID
                            )
                        SELECT
                            p.ProductID,
                            p.productName,
                            COALESCE(s.SafetyEventCount, 0) AS SafetyEventCount,
                            COALESCE(r.RecallCount, 0) AS RecallCount
                        FROM product p
                        LEFT JOIN safety_summary s ON p.ProductID = s.ProductID
                        LEFT JOIN recall_summary r ON p.ProductID = r.ProductID
                        ORDER BY SafetyEventCount DESC, RecallCount DESC;

                    SELECT
                        c.CategoryName,
                        COUNT(s.EventID) AS SafetyEventCount,
                        COUNT(DISTINCT p.ProductID) AS AffectedProductCount
                    FROM product_category c
                    LEFT JOIN product p
                        ON c.CategoryID = p.CategoryID
                    LEFT JOIN safety_event s
                        ON p.ProductID = s.ProductID
                    GROUP BY c.CategoryID, c.CategoryName
                    ORDER BY SafetyEventCount DESC, CategoryName;

                    SELECT
                        CASE
                            WHEN GROUPING(c.CategoryName) = 1 THEN 'Grand Total'
                            ELSE c.CategoryName
                        END AS Category,
                        COUNT(DISTINCT p.ProductID) AS TotalProducts,
                        COUNT(DISTINCT CASE
                            WHEN s.EventID IS NOT NULL THEN p.ProductID
                        END) AS ProductsWithEvents,
                        COUNT(DISTINCT CASE
                            WHEN s.EventID IS NULL THEN p.ProductID
                        END) AS ProductsWithoutEvents,
                        COUNT(s.EventID) AS SafetyEventCount
                    FROM product_category c
                    LEFT JOIN product p ON c.CategoryID = p.CategoryID
                    LEFT JOIN safety_event s ON p.ProductID = s.ProductID
                    GROUP BY c.CategoryName WITH ROLLUP;

                    SELECT
                        c.CategoryName,
                        COUNT(DISTINCT p.ProductID) AS TotalProducts,
                        COUNT(DISTINCT
                            CASE WHEN s.EventID IS NOT NULL
                            THEN p.ProductID END
                        ) AS ProductsWithEvents,
                        COUNT(DISTINCT
                            CASE WHEN s.EventID IS NULL
                            THEN p.ProductID END
                        ) AS ProductsWithoutEvents
                    FROM product_category c
                    LEFT JOIN product p
                        ON c.CategoryID = p.CategoryID
                    LEFT JOIN safety_event s
                        ON p.ProductID = s.ProductID
                    GROUP BY c.CategoryID, c.CategoryName
                    ORDER BY c.CategoryName;

                    SELECT
                        'Category and Severity' AS SummaryLevel,
                        c.CategoryName,
                        s.Severity,
                        COUNT(s.EventID) AS EventCount
                    FROM product_category c
                    JOIN product p ON c.CategoryID = p.CategoryID
                    JOIN safety_event s ON p.ProductID = s.ProductID
                    GROUP BY c.CategoryName, s.Severity

                    UNION ALL

                    SELECT
                        'Category Subtotal',
                        c.CategoryName,
                        'All Severities',
                        COUNT(s.EventID)
                    FROM product_category c
                    JOIN product p ON c.CategoryID = p.CategoryID
                    JOIN safety_event s ON p.ProductID = s.ProductID
                    GROUP BY c.CategoryName

                    UNION ALL

                    SELECT
                        'Severity Subtotal',
                        'All Categories',
                        s.Severity,
                        COUNT(s.EventID)
                    FROM safety_event s
                    JOIN product p ON s.ProductID = p.ProductID
                    JOIN product_category c ON p.CategoryID = c.CategoryID
                    GROUP BY s.Severity

                    UNION ALL

                    SELECT
                        'Grand Total',
                        'All Categories',
                        'All Severities',
                        COUNT(*)
                    FROM safety_event;

                    SELECT
                        m.ManufacturerName,
                        COUNT(p.ProductID) AS ProductCount,
                        GROUP_CONCAT(
                            p.productName
                            ORDER BY p.productName
                            SEPARATOR ', '
                        ) AS ProductList
                    FROM manufacturer m
                    LEFT JOIN product p
                        ON m.ManufacturerID = p.ManufacturerID
                    GROUP BY m.ManufacturerID, m.ManufacturerName
                    ORDER BY ProductCount DESC, m.ManufacturerName;

                    WITH manufacturer_events AS (
                        SELECT
                            m.ManufacturerID,
                            m.ManufacturerName,
                            COUNT(s.EventID) AS SafetyEventCount
                        FROM manufacturer m
                        LEFT JOIN product p ON m.ManufacturerID = p.ManufacturerID
                        LEFT JOIN safety_event s ON p.ProductID = s.ProductID
                        GROUP BY m.ManufacturerID, m.ManufacturerName
                    )
                    SELECT
                        ManufacturerName,
                        SafetyEventCount,
                        RANK() OVER (ORDER BY SafetyEventCount DESC) AS EventRank
                    FROM manufacturer_events
                    ORDER BY EventRank, ManufacturerName;

                    SELECT
                        EventID,
                        ProductID,
                        EventDate,
                        LAG(EventDate) OVER (
                            ORDER BY EventDate, EventID
                        ) AS PreviousEventDate,
                        LEAD(EventDate) OVER (
                            ORDER BY EventDate, EventID
                        ) AS NextEventDate,
                        COUNT(*) OVER (
                            ORDER BY EventDate, EventID
                            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
                        ) AS RunningEventCount
                    FROM safety_event
                    ORDER BY EventDate, EventID;

