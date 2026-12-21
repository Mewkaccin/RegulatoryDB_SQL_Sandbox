# this is a dictionary of queries that can be used in the application. Each query has a description and the SQL code to execute it. 
# The queries are organized into categories for easier navigation.
QUERY_LIBRARY = {
    # Set Operations examples: UNION, INTERSECT, EXCEPT
    "Set Operations": {
        "description": "Combine or compare results from multiple queries.",
        "queries": {
            "Products with Safety Events or Recalls": {
                "description": "Find products associated with either a reported safety event or a recall. UNION combines the two result sets and removes duplicates.",
                "sql": """
                    SELECT p.ProductID, p.productName, 'Safety Event' AS RecordType
                    FROM product p
                    JOIN safety_event s ON p.ProductID = s.ProductID

                    UNION

                    SELECT p.ProductID, p.productName, 'Recall' AS RecordType
                    FROM product p
                    JOIN recall r ON p.ProductID = r.ProductID

                    ORDER BY ProductID, RecordType;
                """
            },
            "Products with Both Safety Events and Recalls": {
                "description": "Identify products appearing in both the safety-event and recall datasets using INTERSECT.",
                "sql": """
                    SELECT p.ProductID, p.productName
                    FROM product p
                    JOIN safety_event s ON p.ProductID = s.ProductID

                    INTERSECT

                    SELECT p.ProductID, p.productName
                    FROM product p
                    JOIN recall r ON p.ProductID = r.ProductID;
                """
            }
        }
    },

    #set membership and comparison examples: IN, NOT IN, ANY, ALL, using subqueries to compare results
    "Set Membership and Comparison": {
        "description": "Filter records using membership conditions and comparisons against other query results.",
        "queries": {
            "Products with Open Recalls": {
                "description": "Use IN to identify products whose IDs appear in the set of products with open recalls.",
                "sql": """
                    SELECT ProductID, productName
                    FROM product
                    WHERE ProductID IN (
                        SELECT ProductID
                        FROM recall
                        WHERE RecallStatus = 'Open'
                    )
                    ORDER BY ProductID;
                """
            },
            "Manufacturers with Above-Average Product Counts": {
                "description": "Compare each manufacturer's product count against the average product count across all manufacturers.",
                "sql": """
                    WITH manufacturer_counts AS (
                    SELECT
                        m.ManufacturerID,
                        m.ManufacturerName,
                        COUNT(p.ProductID) AS ProductCount
                    FROM manufacturer m
                    LEFT JOIN product p
                        ON m.ManufacturerID = p.ManufacturerID
                    GROUP BY m.ManufacturerID, m.ManufacturerName
                )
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
                """
            }
        }
    },
    # WITH queries examples: Common Table Expressions (CTEs) to organize multi-stage queries
    "WITH Subqueries": {
        "description": "Use Common Table Expressions to organize multi-stage queries.",
        "queries": {
            "Product Safety and Recall Summary": {
                "description": "Build separate summaries for safety events and recalls, then combine them to show each product's recorded activity.",
                "sql": """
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
                """
            },
            "Safety Events by Product Category": {
                "description": "Summarize the number of safety events and affected products for each product category, using LEFT JOINs to include categories with no events.",
                "sql": """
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
                """
            }
        }
    },

    # Aggregation examples: GROUP BY, HAVING, ROLLUP, CUBE, conditional aggregation, and aggregate functions
    "Advanced Aggregation": {
        "description": "Demonstrate advanced grouping, conditional aggregation, and aggregate functions.",
        "queries": {
            "Product and Safety Event Totals with ROLLUP": {
                "description": "Summarize products and safety events by category, including a grand-total row. GROUPING() distinguishes the total from category rows.",
                "sql": """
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
                """
            },
            "Products With and Without Safety Events": {
                "description": "Use conditional aggregation to count products with and without recorded safety events in each category.",
                "sql": """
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
                """
            },
            "CUBE-Style Category and Severity Summary": {
                "description": "Emulate CUBE using UNION ALL to calculate category-and-severity totals, category subtotals, severity subtotals, and a grand total.",
                "sql": """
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
                """
            },
            "Manufacturer Product Lists": {
                "description": "Use GROUP_CONCAT to produce a readable list of products associated with each manufacturer.",
                "sql": """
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
                """
            }
        }
    },

    "OLAP Queries": {
        "description": "Use window functions to rank records, compare sequential observations, and calculate running totals.",
        "queries": {
            "Manufacturer Safety Event Rankings": {
                "description": "Rank manufacturers by safety-event counts using RANK.",
                "sql": """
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
                """
            },
            # this query below uses the rows between unbounded preceding and current row to calculate the running count of safety events for each product, 
            # which is an interesting query we learned in live session 2.
            "Safety Event Timeline and Running Count": {
                "description": "Use LAG and LEAD to examine neighboring event dates, and a window frame to calculate the cumulative number of reported events.",
                "sql": """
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
                """
            }
        }
    },
}
