"""Database discovery and CRUD operations for the RegulaDB sandbox."""

# this is a python script to execute a full range of CRUD operations on regula_db database.
# it is the operational module called by both the GUI and the command-line interface (CLI) to perform database discovery, schema inspection, 
# record retrieval, record search, record insertion, record update, and record deletion.
from mysql.connector import Error 
from database import create_connection
import re
import time # will show the execution time of queries for performance analysis and optimization.

DATABASE_NAME = "regula_db"

def _get_object_type(cursor, object_name):
    """Check whether a database object is a base table or view."""

    query = """
        SELECT TABLE_TYPE
        FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_SCHEMA = %s
          AND TABLE_NAME = %s
    """

    cursor.execute(query, (DATABASE_NAME, object_name))
    result = cursor.fetchone()

    return result["TABLE_TYPE"] if result else None


def get_database_objects():
    """Return all base tables and views in the database.

    Returns:
        A (success, result) tuple. On success, result contains "tables" and
        "views" lists; on failure, result contains an error message.
    """

    connection = None
    cursor = None

    try:
        connection = create_connection()
        cursor = connection.cursor(dictionary=True)
        # the query below retrieves base/view tables from the INFORMATION_SCHEMA.
        query = """
            SELECT
                TABLE_NAME,
                TABLE_TYPE
            FROM INFORMATION_SCHEMA.TABLES
            WHERE TABLE_SCHEMA = %s 
            ORDER BY TABLE_TYPE, TABLE_NAME
        """

        cursor.execute(query, (DATABASE_NAME,))
        results = cursor.fetchall()

        objects = {
            "tables": [],
            "views": []
        }

        for row in results:
            if row["TABLE_TYPE"] == "BASE TABLE":
                objects["tables"].append(row["TABLE_NAME"])
            elif row["TABLE_TYPE"] == "VIEW":
                objects["views"].append(row["TABLE_NAME"])

        return True, objects

    except Error as e:
        return False, f"Database discovery failed: {e}"

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

# this function retrieves column, primary key, and foreign key information for a specified table. 

def get_table_metadata(table_name):
    """Return column, primary key, and foreign-key metadata for an object.

    Args:
        table_name: Name of an existing base table or view.

    Returns:
        A (success, result) tuple. On success, result contains metadata for the
        object; on failure, result contains an error message.
    """

    connection = None
    cursor = None

    try:
        connection = create_connection()
        cursor = connection.cursor(dictionary=True)

        object_type = _get_object_type(cursor, table_name)

        if object_type is None:
            return False, f"Database object '{table_name}' does not exist."
        # the query below retrieves column information from the INFORMATION_SCHEMA.
        column_query = """
            SELECT
                COLUMN_NAME,
                DATA_TYPE,
                COLUMN_TYPE,
                IS_NULLABLE,
                COLUMN_DEFAULT,
                COLUMN_KEY,
                EXTRA,
                ORDINAL_POSITION
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_SCHEMA = %s
              AND TABLE_NAME = %s
            ORDER BY ORDINAL_POSITION
        """

        cursor.execute(column_query, (DATABASE_NAME, table_name))
        columns = cursor.fetchall()

        primary_keys = [
            column["COLUMN_NAME"]
            for column in columns
            if column["COLUMN_KEY"] == "PRI"
        ]
        # the query below retrieves foreign key information from the INFORMATION_SCHEMA.
        foreign_key_query = """
            SELECT
                COLUMN_NAME,
                CONSTRAINT_NAME,
                REFERENCED_TABLE_NAME,
                REFERENCED_COLUMN_NAME
            FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
            WHERE TABLE_SCHEMA = %s
              AND TABLE_NAME = %s
              AND REFERENCED_TABLE_NAME IS NOT NULL
            ORDER BY COLUMN_NAME
        """
        
        cursor.execute(foreign_key_query, (DATABASE_NAME, table_name))
        foreign_keys = cursor.fetchall()

        metadata = {
            "table_name": table_name,
            "object_type": object_type,
            "columns": columns,
            "primary_keys": primary_keys,
            "foreign_keys": foreign_keys
        }

        return True, metadata

    except Error as e:
        return False, f"Schema inspection failed: {e}"

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

#this function retrieves all records from a specified base table or view. 
def get_all_records(table_name):
    """Return every record from a base table or view.

    Args:
        table_name: Name of an existing base table or view.

    Returns:
        A (success, result) tuple containing records or an error message.
    """

    connection = None
    cursor = None

    try:
        connection = create_connection()
        cursor = connection.cursor(dictionary=True)

        object_type = _get_object_type(cursor, table_name)

        if object_type is None:
            return False, f"Database object '{table_name}' does not exist."

        # The table name must come from the database metadata.
        query = f"SELECT * FROM `{table_name}`"

        cursor.execute(query)
        records = cursor.fetchall()

        return True, records

    except Error as e:
        return False, f"Record retrieval failed: {e}"

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def get_distinct_column_values(table_name, column_name):
    """Return sorted, distinct, non-NULL values from a column.

    Args:
        table_name: Name of an existing base table or view.
        column_name: Name of a valid column in that object.

    Returns:
        A (success, result) tuple containing values or an error message.
    """

    connection = None
    cursor = None

    try:
        success, metadata = get_table_metadata(table_name)

        if not success:
            return False, metadata

        columns = {
            column["COLUMN_NAME"]
            for column in metadata["columns"]
        }

        if column_name not in columns:
            return False, f"Invalid column name: {column_name}"

        connection = create_connection()
        cursor = connection.cursor(dictionary=True)

        # Table and column names are validated against database metadata.
        query = f"""
            SELECT DISTINCT `{column_name}`
            FROM `{table_name}`
            WHERE `{column_name}` IS NOT NULL
            ORDER BY `{column_name}`
        """

        cursor.execute(query)
        results = cursor.fetchall()

        values = [row[column_name] for row in results]

        return True, values

    except Error as e:
        return False, f"Distinct value retrieval failed: {e}"

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()



# the search function supports both exact and partial matching, with validation of table and column names against the database metadata to prevent SQL injection.
def search_records(table_name, column_name, search_value, partial_match=False):
    """Search records using exact or partial matching.

    Args:
        table_name: Valid base-table or view name.
        column_name: Valid column name from the supplied object.
        search_value: Value to search for. It cannot be NULL.
        partial_match: Use a case-dependent LIKE match when True.

    Returns:
        A (success, result) tuple. On success, result contains matching records;
        on failure, it contains an error message.
    """

    connection = None
    cursor = None

    try:
        success, metadata = get_table_metadata(table_name)

        if not success:
            return False, metadata

        columns = {
            column["COLUMN_NAME"]: column
            for column in metadata["columns"]
        }

        if column_name not in columns:
            return False, f"Invalid column name: {column_name}"

        if search_value is None:
            return False, "Search value cannot be NULL."

        column = columns[column_name]

        if partial_match:
            text_types = {
                "char", "varchar", "tinytext",
                "text", "mediumtext", "longtext"
            }

            if column["DATA_TYPE"].lower() not in text_types:
                return False, "Partial matching is only supported for text columns."

        connection = create_connection()
        cursor = connection.cursor(dictionary=True)
        # The table and column names must come from the database metadata to prevent SQL injection.
        # The matching type is determined by the partial_match parameter, which uses LIKE for partial matching and = for exact matching.
        if partial_match:
            query = f"""
                SELECT *
                FROM `{table_name}`
                WHERE `{column_name}` LIKE %s
            """
            parameters = (f"%{search_value}%",)

        else:
            query = f"""
                SELECT *
                FROM `{table_name}`
                WHERE `{column_name}` = %s
            """
            parameters = (search_value,)

        cursor.execute(query, parameters)
        records = cursor.fetchall()

        return True, records

    except Error as e:
        return False, f"Record search failed: {e}"

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def _validate_foreign_keys(cursor, foreign_keys, values):
    """Validate supplied foreign-key values against referenced records."""

    for fk in foreign_keys:
        column_name = fk["COLUMN_NAME"]

        if column_name not in values or values[column_name] is None:
            continue

        parent_table = fk["REFERENCED_TABLE_NAME"]
        parent_column = fk["REFERENCED_COLUMN_NAME"]

        query = f"""
            SELECT 1
            FROM `{parent_table}`
            WHERE `{parent_column}` = %s
            LIMIT 1
        """

        cursor.execute(query, (values[column_name],))

        if cursor.fetchone() is None:
            return False, (
                f"Invalid foreign key: {column_name} "
                f"value {values[column_name]} does not exist "
                f"in {parent_table}.{parent_column}."
            )

    return True, None


def execute_sql_query(query):
    """Execute a read-only query that returns a result set.

    Args:
        query: SQL SELECT-style query to execute.

    Returns:
        A (success, result) tuple. On success, result contains the columns, rows,
        row count, and execution time; on failure, it contains an error message.
    """

    connection = None
    cursor = None

    try:
        connection = create_connection()

        # Keep analytical queries read-only.
        connection.start_transaction(readonly=True)
        cursor = connection.cursor()

        start_time = time.perf_counter()
        cursor.execute(query)

        if cursor.description is None:
            return False, "This function only supports queries that return a result set."

        rows = cursor.fetchall()
        elapsed_time = time.perf_counter() - start_time

        columns = [
            column[0]
            for column in cursor.description
        ]

        return True, {
            "columns": columns,
            "rows": rows,
            "row_count": len(rows),
            "execution_time": elapsed_time
        }

    except Error as e:
        return False, f"SQL query failed: {e}"

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


def validate_sql_query(query):
    """Validate a single SELECT-style query without executing it."""

    statement = query.strip()
    if not statement:
        return False, "Please enter a SQL query to describe."

    if statement.endswith(";"):
        statement = statement[:-1].rstrip()

    if ";" in statement:
        return False, "Enter one SQL statement at a time."

    if not re.match(r"^(SELECT|WITH)\b", statement, re.IGNORECASE):
        return False, "Only SELECT queries can be described."

    connection = None
    cursor = None

    try:
        connection = create_connection()
        if connection is None:
            return False, "Could not connect to the database; query was not validated."

        connection.start_transaction(readonly=True)
        cursor = connection.cursor()
        cursor.execute(f"EXPLAIN {statement}")
        cursor.fetchall()
        return True, None
    except Error as e:
        if e.errno == 1064:
            return False, f"Syntax error: {e}. Re-enter or correct the query."
        return False, (
            f"Query could not be validated: {e}. Check the syntax and "
            "table or column names."
        )
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# this function inserts new records into any base table and handles auto-increment and generated columns appropriately.
def insert_record(table_name, values):
    """Insert a record into a base table.

    Args:
        table_name: Name of an existing base table.
        values: Mapping of insertable column names to values.

    Returns:
        A (success, result) tuple. On success, result contains a confirmation
        and inserted ID; on failure, it contains an error message.
    """

    connection = None
    cursor = None

    try:
        success, metadata = get_table_metadata(table_name)

        if not success:
            return False, metadata

        if metadata["object_type"] != "BASE TABLE":
            return False, "INSERT is not allowed on database views."

        connection = create_connection()
        cursor = connection.cursor(dictionary=True)

        columns = metadata["columns"]

        # Identify auto-increment and generated columns.
        auto_columns = [
            column["COLUMN_NAME"]
            for column in columns
            if "auto_increment" in column["EXTRA"].lower()
        ]

        generated_columns = [
            column["COLUMN_NAME"]
            for column in columns
            if "generated" in column["EXTRA"].lower()
        ]

        excluded_columns = auto_columns + generated_columns

        # Validate supplied column names.
        valid_columns = {
            column["COLUMN_NAME"]
            for column in columns
            if column["COLUMN_NAME"] not in excluded_columns
        }

        unknown_columns = set(values) - valid_columns

        if unknown_columns:
            return False, f"Invalid or non-insertable columns: {unknown_columns}"

        # Check required fields.
        missing_fields = []
        #loop through the columns to check for required fields that are missing or NULL in the provided values.
        for column in columns:
            name = column["COLUMN_NAME"]

            if name in excluded_columns:
                continue

            if (
                column["IS_NULLABLE"] == "NO"
                and column["COLUMN_DEFAULT"] is None
                and name not in values
            ):
                missing_fields.append(name)

            if (
                column["IS_NULLABLE"] == "NO"
                and values.get(name) is None
                and name in values
            ):
                missing_fields.append(name)

        if missing_fields:
            return False, f"Required fields missing or NULL: {missing_fields}"

        
        # Validate supplied foreign-key values.
        success, error = _validate_foreign_keys(
        cursor,
        metadata["foreign_keys"],
        values)

        if not success:
            return False, error

        # Construct the INSERT statement.
        column_names = list(values.keys())

        quoted_columns = ", ".join(
            f"`{column}`" for column in column_names
        )

        placeholders = ", ".join(["%s"] * len(column_names))

        query = f"""
            INSERT INTO `{table_name}` ({quoted_columns})
            VALUES ({placeholders})
        """

        parameters = tuple(values[column] for column in column_names)

        cursor.execute(query, parameters)
        connection.commit()

        new_id = cursor.lastrowid

        return True, {
            "message": "Record inserted successfully.",
            "inserted_id": new_id
        }

    except Error as e:
        if connection:
            connection.rollback()

        return False, f"Record insertion failed: {e}"

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()


# This function validates the table name, primary key, editable columns, required fields, and foreign-key values 
# before constructing and executing an UPDATE statement. It also handles transaction management to ensure data integrity.
def update_record(table_name, record_id, values):
    """Update a record in a base table.

    Args:
        table_name: Name of an existing base table.
        record_id: Value of the table's single-column primary key.
        values: Mapping of editable column names to new values.

    Returns:
        A (success, result) tuple containing a confirmation or an error message.
    """

    connection = None
    cursor = None

    try:
        success, metadata = get_table_metadata(table_name)
        #loop through the metadata to check if the table is a base table, has a single-column primary key, and if the provided values are valid for updating.
        if not success:
            return False, metadata

        if metadata["object_type"] != "BASE TABLE":
            return False, "UPDATE is not allowed on database views."

        primary_keys = metadata["primary_keys"]

        if len(primary_keys) != 1:
            return False, "A single-column primary key is required."

        if not values:
            return False, "No fields were provided for updating."

        pk_column = primary_keys[0]

        # Identify valid, editable columns.
        valid_columns = {
            column["COLUMN_NAME"]: column
            for column in metadata["columns"]
            if (
                column["COLUMN_NAME"] != pk_column
                and "auto_increment" not in column["EXTRA"].lower()
                and "generated" not in column["EXTRA"].lower()
            )
        }

        unknown_columns = set(values) - set(valid_columns)

        if unknown_columns:
            return False, f"Invalid or non-editable columns: {unknown_columns}"

        # Validate required fields.
        for column_name, value in values.items():
            column = valid_columns[column_name]

            if value is None and column["IS_NULLABLE"] == "NO":
                return False, f"{column_name} cannot be NULL."

        connection = create_connection()
        cursor = connection.cursor(dictionary=True)

        # Confirm that the target record exists.
        check_query = f"""
            SELECT 1
            FROM `{table_name}`
            WHERE `{pk_column}` = %s
        """

        cursor.execute(check_query, (record_id,))

        if cursor.fetchone() is None:
            return False, f"Record with {pk_column} = {record_id} not found."

        # Validate supplied foreign-key values.
        success, error = _validate_foreign_keys(
            cursor,
            metadata["foreign_keys"],
            values
            )

        if not success:
            return False, error

        # Construct the UPDATE statement.
        assignments = ", ".join(
            f"`{column}` = %s" for column in values
        )

        query = f"""
            UPDATE `{table_name}`
            SET {assignments}
            WHERE `{pk_column}` = %s
        """

        parameters = tuple(values.values()) + (record_id,)

        cursor.execute(query, parameters)
        connection.commit()

        return True, "Record updated successfully."

    except Error as e:
        if connection:
            connection.rollback()

        return False, f"Record update failed: {e}"

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()



# This function validates the table name, primary key, and ensures that the specified record exists before 
# executing a DELETE statement. It also handles transaction management to maintain data integrity.
def delete_record(table_name, record_id):
    """Delete a record from a base table.

    Args:
        table_name: Name of an existing base table.
        record_id: Value of the table's single-column primary key.

    Returns:
        A (success, result) tuple containing a confirmation or an error message.
    """

    connection = None
    cursor = None

    try:
        success, metadata = get_table_metadata(table_name)

        if not success:
            return False, metadata

        if metadata["object_type"] != "BASE TABLE":
            return False, "DELETE is not allowed on database views."

        primary_keys = metadata["primary_keys"]

        if len(primary_keys) != 1:
            return False, "A single-column primary key is required."

        pk_column = primary_keys[0]

        connection = create_connection()
        cursor = connection.cursor()

        query = f""" 
            DELETE FROM `{table_name}`
            WHERE `{pk_column}` = %s
        """

        cursor.execute(query, (record_id,))

        if cursor.rowcount == 0:
            connection.rollback()
            return False, f"Record with {pk_column} = {record_id} not found."

        connection.commit()

        return True, "Record deleted successfully."

    except Error as e:
        if connection:
            connection.rollback()

        return False, f"Record deletion failed: {e}"

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

