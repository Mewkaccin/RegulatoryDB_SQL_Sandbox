### RegulaDB Sandbox — MySQL Database Management and Advanced SQL Applications

## 1. Project Overview

*The RegulaDB Sandbox is a Python-based application project built around a MySQL relational database containing fictional regulatory product information. It demonstrates database management, record-level operations, and advanced SQL analysis through graphical and command-line interfaces.*

*The project provides a graphical SQL Query Workbench and a command-line interface. It supports database browsing, metadata-driven CRUD operations, and the execution of prepared SQL queries covering set operations, subqueries, advanced aggregation, and OLAP techniques.*

*Together, the interfaces demonstrate relational database interaction, Python application development, SQL query implementation, and the integration of database functionality into user-friendly interfaces.*

## 2. Prerequisites

The project requires the following software, tools, and technologies:

| Requirement | Description |
|---|---|
| Python 3 | Programming language used to develop the applications |
| MySQL 8.0.31 or later | Relational database management system; required for the advanced SQL features used in the query library |
| Tkinter | Python GUI toolkit used for the graphical interfaces |
| MySQL Connector/Python 26.10.0 | Python driver for connecting to MySQL |
| python-dotenv 1.2.4 | Loads database configuration from environment variables |

**MySQL Compatibility Note:** The advanced SQL query library uses features such as Common Table Expressions (CTEs), window functions, and `INTERSECT`. MySQL 8.0 or later is required for CTEs and window functions, while `INTERSECT` requires MySQL 8.0.31 or later. Therefore, MySQL 8.0.31 or later is recommended for full query-library compatibility.

The Python package dependencies are listed in `requirements.txt`.

## 3. Create and Generate the Database

The database is designed to be recreated locally from the SQL files in `01_DB_Setup`. It uses the database name `regula_db`, seven related tables, and fictional mock data that is suitable for demonstrations and SQL exercises.

### 3.1 Database Creation Workflow

Run the setup files from the project root in this order:

| Script | Purpose |
|---|---|
| `01_DB_Setup/00_create_database.sql` | Creates `regula_db` with the `utf8mb4` character set and `utf8mb4_0900_ai_ci` collation. |
| `01_DB_Setup/01_create_tables.sql` | Creates the seven InnoDB tables and their primary-key, foreign-key, and base index definitions. |
| `01_DB_Setup/03_mock_data.sql` | Inserts fictional categories, manufacturers, products, submissions, decisions, safety events, and recalls. |
| `01_DB_Setup/02_verify_tables.sql` | Displays the tables, structures, record counts, storage engines, and key/index information. |

The scripts are intentionally separate so that you can inspect each stage, rebuild the database, or create your own data-loading exercises.

### 3.2 Generate the Database with MySQL

Open a terminal in the project root and run the following PowerShell commands. Replace `your_mysql_user` with a MySQL account that has permission to create databases and tables.

```powershell
Get-Content .\01_DB_Setup\00_create_database.sql | mysql -u your_mysql_user -p
Get-Content .\01_DB_Setup\01_create_tables.sql | mysql -u your_mysql_user -p
Get-Content .\01_DB_Setup\03_mock_data.sql | mysql -u your_mysql_user -p
Get-Content .\01_DB_Setup\02_verify_tables.sql | mysql -u your_mysql_user -p
```

You can also start the MySQL client and execute the scripts with `SOURCE`:

```sql
SOURCE 01_DB_Setup/00_create_database.sql;
SOURCE 01_DB_Setup/01_create_tables.sql;
SOURCE 01_DB_Setup/03_mock_data.sql;
SOURCE 01_DB_Setup/02_verify_tables.sql;
```

Run `03_mock_data.sql` once on a newly created database. The table creation script does not use `IF NOT EXISTS`, and the mock-data script inserts explicit primary-key values, so rerunning either script against an existing database may produce duplicate or table-already-exists errors.

To rebuild the sandbox from scratch, first drop the database only if you are certain that it contains no data you want to keep:

```sql
DROP DATABASE IF EXISTS regula_db;
```

Then rerun the four setup commands in order.

### 3.3 Schema and Table Design

The schema models a fictional regulatory product lifecycle. `product` is the central table, while the surrounding tables capture classification, manufacturer, submission, decision, safety, and recall information.

The visual schema is available in [`00_Project_Documentation/RegulaDB_Schema.png`](00_Project_Documentation/RegulaDB_Schema.png).

| Table | Purpose | Main Relationships |
|---|---|---|
| `product_category` | Defines product categories and their descriptions. | Referenced by `product`. |
| `manufacturer` | Stores manufacturer identity and location details. | Referenced by `product` and `regulatory_submission`. |
| `product` | Stores a product's name, brand, description, status, and market-entry date. | References `product_category` and `manufacturer`; referenced by submissions, safety events, and recalls. |
| `regulatory_submission` | Records a submission for a product by an applicant manufacturer. | References `product` and `manufacturer`; referenced by `regulatory_decision`. |
| `regulatory_decision` | Records a decision made for a submission. | References `regulatory_submission`. |
| `safety_event` | Records a reported safety event for a product. | References `product`. |
| `recall` | Records a product recall, reason, class, status, and resolution date. | References `product`. |

The tables use InnoDB, unsigned integer surrogate keys, and `ON DELETE RESTRICT`/`ON UPDATE CASCADE` foreign-key behavior. This prevents accidental deletion of referenced records while allowing primary-key changes to propagate.

The mock-data script loads 15 categories, 19 manufacturers, 30 products, 30 submissions, 30 decisions, 30 safety events, and 20 recalls. These connected datasets are large enough to demonstrate joins, grouping, subqueries, set operations, window functions, and analytical queries without requiring external data.

### 3.4 Database Object Implementation

The optional objects in `02_DB_Objects` build on the base tables and are useful for demonstrating how SQL can package recurring logic and improve query readability.

**Indexes**

The table creation script defines primary keys, foreign-key indexes, and a unique category-name index. `02_DB_Objects/01_indexes/01_create_indexes.sql` adds five additional indexes for common access patterns:

- Application-number lookup for submissions.
- Composite product/date lookup for safety events.
- Composite product/date lookup for recalls.
- Recall-status and recall-date lookup.
- Composite product/submission-date lookup.

**Views**

`02_DB_Objects/02_views/01_create_views.sql` creates three reusable reports:

- `vw_regulatory_submission_overview` joins submissions with products and applicant manufacturers.
- `vw_product_safety_overview` summarizes safety-event and recall counts for every product.
- `vw_recall_monitoring` combines recall, product, and manufacturer details for monitoring reports.

**Triggers**

`02_DB_Objects/04_triggers/01_create_triggers.sql` creates two automated rules:

- After a decision is inserted, `trg_decision_after_insert_sync_status` updates the related submission status.
- Before a recall is inserted, `trg_recall_before_insert_validate_dates` rejects a resolution date that precedes the recall date.

**Procedures**

`02_DB_Objects/05_procedures/01_create_procedures.sql` creates two reusable workflows:

- `sp_get_product_history` returns four result sets for a product: identity, submissions and decisions, safety events, and recalls.
- `sp_get_recalls_by_status` filters the recall-monitoring view by status and orders the result by recall date.

The repository also includes reusable functions for counting product safety events and recalls in `02_DB_Objects/06_functions`, as well as temporary-table examples in `02_DB_Objects/03_temporary_tables`.

### 3.5 Add the Optional Database Objects

After creating the base tables and mock data, run the object scripts in numbered order from the project root:

```powershell
Get-Content .\02_DB_Objects\01_indexes\01_create_indexes.sql | mysql -u your_mysql_user -p
Get-Content .\02_DB_Objects\02_views\01_create_views.sql | mysql -u your_mysql_user -p
Get-Content .\02_DB_Objects\03_temporary_tables\01_create_temp_tables.sql | mysql -u your_mysql_user -p
Get-Content .\02_DB_Objects\04_triggers\01_create_triggers.sql | mysql -u your_mysql_user -p
Get-Content .\02_DB_Objects\05_procedures\01_create_procedures.sql | mysql -u your_mysql_user -p
Get-Content .\02_DB_Objects\06_functions\01_create_functions.sql | mysql -u your_mysql_user -p
```

Each object directory also contains a `02_verify_*.sql` script. Run the matching verification script to inspect the created object and its behavior.

### 3.6 Suggested SQL Practice Flow

For a classroom demonstration or self-guided practice:

1. Run `02_verify_tables.sql` and inspect each table's structure.
2. Use `DESCRIBE` and `SHOW INDEX` to connect table definitions with query performance.
3. Start with simple `SELECT`, `WHERE`, `ORDER BY`, and `GROUP BY` statements.
4. Add joins across products, manufacturers, submissions, decisions, safety events, and recalls.
5. Compare the views with equivalent hand-written joins.
6. Test the triggers by inserting valid and invalid records in a disposable sandbox database.
7. Call the procedures and functions to see how reusable database logic is structured.
8. Use `03_Query_Library` for advanced set, subquery, CTE, aggregation, and OLAP exercises.

## 4. Setup and Execution

### 4.1 Prepare the Environment

The project includes a root-level `requirements.txt` file that lists the Python dependencies shared by both applications. Each application maintains its own virtual environment.

Open the corresponding application folder in VS Code and ensure its virtual environment is active before installing dependencies or running the application.

From the project root, create your local environment file from the safe template and replace the placeholder values with your MySQL credentials:

```powershell
Copy-Item .env.example .env
```

The `.env` file is intentionally ignored by Git. Do not commit real database credentials.

To install the dependencies, run the following command from either application folder:

```powershell
python -m pip install -r ..\requirements.txt
```

### 4.2 Run the SQL Applications

Open the `05_Applications` folder in VS Code. With its virtual environment active, run the appropriate command.

**Graphical SQL Query Workbench:**

```powershell
python main.py
```

**Command-Line Interface:**

```powershell
python crud_terminal.py
```

The database must be available and configured before launching either application. The application directory includes its `database.py` module and virtual environment.

## 5. Application Usage

### 5.1 SQL Application Interfaces

The final project provides two interfaces for database interaction.

**Graphical SQL Query Workbench (`main.py`)**

The GUI provides the following functionality:

- Select prepared SQL queries by category.
- View and edit SQL statements in the query editor.
- Enter free-form SQL in the Interactive Input & Output category.
- Validate and describe a query with the Describe Query button.
- Execute queries through the Run function.
- Display query results in a structured table.
- View returned row counts and query execution time.
- Clear the query editor when needed.

**Command-Line Interface (`crud_terminal.py`)**

The CLI provides database browsing and record management functionality:

- Browse database tables and views.
- Inspect table structures and metadata.
- Retrieve and search records.
- Insert, update, and delete records.
- Execute custom SQL statements.
- Review query results and execution time.

The CLI and GUI provide complementary ways to interact with the database.

---

## 6. SQL Queries

The project includes a library of 12 prepared SQL queries organized into five categories. These queries demonstrate advanced SQL techniques using the RegulaDB database.

| Category | Techniques Demonstrated |
|---|---|
| Set Operations | UNION and INTERSECT |
| Set Membership and Comparison | IN predicates and comparison subqueries |
| WITH Subqueries | Common Table Expressions (CTEs) and chained CTEs |
| Advanced Aggregation | GROUP_CONCAT, conditional aggregation, and ROLLUP |
| OLAP | Window functions, ranking, running aggregates, and CUBE-style aggregation |

### 6.1 Key SQL Concepts

**Set Operations**
UNION combines result sets, while INTERSECT identifies records common to multiple query results.

**Set Membership and Comparison**
IN predicates and comparison subqueries identify records based on membership in or comparison with the results of other queries.

**Common Table Expressions (CTEs)**
WITH clauses create named intermediate result sets, improving query organization and allowing multiple query stages to be expressed clearly.

**Advanced Aggregation**
Aggregate functions and GROUP BY extensions summarize data across different levels. GROUP_CONCAT combines values into a single result, while ROLLUP produces hierarchical subtotals.

**Online Analytical Processing (OLAP)**
Window functions support analytical calculations across related rows without collapsing individual records. The query library demonstrates functions such as RANK(), LAG(), LEAD(), and running aggregates.

**Simulated CUBE Analysis**
MySQL does not provide native CUBE or FILTER syntax in the same way as some other database systems. The project demonstrates alternative SQL approaches, including UNION ALL and conditional aggregation, to achieve comparable analytical results. The prepared queries use the fictional regulatory database to examine product information, manufacturers, recalls, safety events, and regulatory submissions.

---

## 7. Code Organization

The final application is contained in `05_Applications`. It includes the graphical SQL workbench, command-line interface, database operations, prepared query library, query-description helpers, and supporting tests.

### 7.1 Applications

```text
05_Applications/
│
├── database.py
├── database_operations.py
├── main.py
├── crud_terminal.py
├── query_library.py
├── query_description.py
├── test_connection.py
└── test_database_operations.py
```

| File | Responsibility |
|---|---|
| `database.py` | Establishes the MySQL database connection. |
| `database_operations.py` | Provides database operations, metadata handling, record validation, and query execution functionality. |
| `main.py` | Implements the graphical SQL Query Workbench. |
| `crud_terminal.py` | Implements the command-line database browsing and CRUD interface. |
| `query_library.py` | Stores the 12 prepared advanced SQL queries and their categories. |
| `query_description.py` | Generates safe summaries and correction suggestions for interactive SQL. |
| `test_connection.py` | Tests database connectivity. |
| `test_database_operations.py` | Tests database operation functionality. |

The root-level `requirements.txt` contains the Python package dependencies shared by the project.
