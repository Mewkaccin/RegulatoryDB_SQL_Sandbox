"""Terminal interface for browsing and modifying RegulaDB sandbox records."""

from database_operations import (
    get_database_objects,
    get_table_metadata,
    get_all_records,
    search_records,
    insert_record,
    update_record,
    delete_record,
    execute_sql_query
)

# this function calculates the maximum width for each column based on the data and formats the output accordingly.
def display_table(columns, rows):
    """Display result columns and rows as an aligned terminal table.

    Args:
        columns: Column names.
        rows: Result rows.
    """

    if not columns:
        print("\nNo result columns to display.")
        return

    formatted_rows = [
        [str(value) if value is not None else "NULL" for value in row]
        for row in rows
    ]

    widths = [
        max(
            len(str(column)),
            max((len(row[index]) for row in formatted_rows), default=0)
        )
        for index, column in enumerate(columns)
    ]

    separator = "+-" + "-+-".join("-" * width for width in widths) + "-+"

    def format_row(values):
        return "| " + " | ".join(
            str(value).ljust(widths[index])
            for index, value in enumerate(values)
        ) + " |"

    print()
    print(separator)
    print(format_row(columns))
    print(separator)

    for row in formatted_rows:
        print(format_row(row))

    print(separator)
    print(f"{len(formatted_rows)} row(s) returned.")


def display_records(records):
    """Display database records in a terminal table.

    Args:
        records: Dictionaries containing field names and values.
    """

    if not records:
        print("\nNo records found.")
        return

    columns = list(records[0].keys())
    rows = [
        [record.get(column) for column in columns]
        for record in records
    ]

    display_table(columns, rows)


#this function is used to display the structure of a table or view including its columns, primary keys, and foreign keys.
def display_table_structure(table_name):
    """Print a table or view's columns and key relationships.

    Args:
        table_name: Name of the database object.
    """

    success, metadata = get_table_metadata(table_name)

    if not success:
        print(metadata)
        return

    print(f"\nObject: {table_name}")
    print(f"Type: {metadata['object_type']}")

    print("\nColumns:")

    for column in metadata["columns"]:
        print(
            f"  {column['COLUMN_NAME']} | "
            f"{column['COLUMN_TYPE']} | "
            f"Nullable: {column['IS_NULLABLE']} | "
            f"Key: {column['COLUMN_KEY']}"
        )

    if metadata["primary_keys"]:
        print(f"\nPrimary Key: {', '.join(metadata['primary_keys'])}")

    if metadata["foreign_keys"]:
        print("\nForeign Keys:")

        for fk in metadata["foreign_keys"]:
            print(
                f"  {fk['COLUMN_NAME']} -> "
                f"{fk['REFERENCED_TABLE_NAME']}."
                f"{fk['REFERENCED_COLUMN_NAME']}"
            )


def get_record_label(table_name, record=None):
    """Return a readable label for a table or record.

    Args:
        table_name: Name of the related table.
        record: Optional record to format.

    Returns:
        A table label when record is omitted, or a record label otherwise.
    """

    labels = {
        "manufacturer": ("manufacturer", "ManufacturerName"),
        "product_category": ("product category", "CategoryName"),
        "product": ("product", "ProductName"),
        "regulatory_submission": ("regulatory submission", "ApplicationNumber"),
        "recall": ("recall", "RecallClass"),
        "safety_event": ("safety event", "EventType"),
        "regulatory_decision": ("regulatory decision", "DecisionType")
    }

    table_label, record_column = labels.get(
        table_name, ("related record", None)
    )

    if record is None:
        return table_label

    if record_column and record.get(record_column) is not None:
        return str(record[record_column])

    # Use another available field if no predefined label is available.
    for column, value in record.items():
        if value is not None:
            return str(value)

    return "No description available"


# The reason for this function is to ensure that when a record is being created or updated, any foreign key references are valid and point to existing records in the parent table. 
# If no suitable parent record exists, the user is given the option to create one, ensuring data integrity and consistency in the database.
def select_foreign_key_value(fk):
    """Prompt the user to select an existing foreign-key record.

    Args:
        fk: Foreign-key metadata containing parent table and column names.

    Returns:
        A (success, selected_value) tuple.
    """

    parent_table = fk["REFERENCED_TABLE_NAME"]
    parent_column = fk["REFERENCED_COLUMN_NAME"]

    success, metadata = get_table_metadata(parent_table)

    if not success:
        print(metadata)
        return False, None

    success, records = get_all_records(parent_table)

    if not success:
        print(records)
        return False, None

    if len(metadata["primary_keys"]) != 1:
        print(f"{parent_table} does not have a supported single-column primary key.")
        return False, None

    if not records:
        print(f"\nNo existing records found in {parent_table}.")
        print("Create a parent record through its own management menu first.")
        return False, None

    print(f"\nAvailable records in {parent_table}:")

    for index, record in enumerate(records, start=1):
        record_id = record[parent_column]
        label = get_record_label(parent_table, record)
        print(f"{index}. {label} (ID: {record_id})")

    print("0. Cancel")

    while True:
        choice = input("\nSelect a record: ").strip()

        if choice == "0":
            return False, None

        if choice.isdigit() and 1 <= int(choice) <= len(records):
            selected_record = records[int(choice) - 1]
            return True, selected_record[parent_column]

        print("Invalid selection. Please choose an available record or 0 to cancel.")


#this function is used to collect a foreign-key value from an existing parent record when the user selects a valid parent record when creating or updating a child record.
def collect_foreign_key_value(fk, required, updating=False):
    """Prompt for a foreign-key value, including update behavior.

    Args:
        fk: Foreign-key metadata.
        required: Whether the relationship is required.
        updating: Whether an existing record is being changed.

    Returns:
        A (status, value) tuple, or ("cancel", None) when cancelled.
    """

    if updating:
        print(f"\nCurrent {fk['COLUMN_NAME']} will remain unchanged unless you select another record.")

        while True:
            choice = input("Change this relationship? (y/n): ")

            if choice in ("", "n"):
                return "skip", None

            if choice == "y":
                success, related_id = select_foreign_key_value(fk)

                if not success:
                    return "cancel", None

                return "value", related_id

            print("Please enter y or n, or press Enter to keep the current relationship.")

    if not required:
        print(f"\nSelect a related record for {fk['COLUMN_NAME']}.")

        while True:
            choice = input(
                "Press Enter to use the database default/NULL, or enter y to select: "
            ).strip().lower()

            if choice == "":
                return "skip", None

            if choice == "y":
                break

            print("Please enter y or press Enter to skip.")

    success, related_id = select_foreign_key_value(fk)

    if not success:
        return "cancel", None

    return "value", related_id

#this function collects a value for an ordinary database column, ensuring that required fields are filled and optional fields can be left blank or set to NULL if allowed.
def collect_column_value(column, required, updating=False):
    """Prompt for a single ordinary database-column value.

    Args:
        column: Column metadata.
        required: Whether the field must have a value.
        updating: Whether this value belongs to an existing record.

    Returns:
        A (status, value) tuple.
    """

    name = column["COLUMN_NAME"]

    while True:
        field_type = "required" if required else "optional"
        value = input(f"{name} ({column['COLUMN_TYPE']}, {field_type}): ").strip()

        if not value:
            if required and not updating:
                print("This field is required.")
                continue

            return "skip", None

        if value.upper() == "NULL":
            if column["IS_NULLABLE"] == "YES":
                return "value", None

            print("This field cannot be NULL.")
            continue

        return "value", value


#this function is used to collect values for all columns of a record, respecting primary-key and foreign-key constraints, 
# and ensuring that required fields are filled while optional fields can be left blank or set to NULL if allowed.
def collect_record_values(metadata, updating=False):
    """Collect user-provided values for a record.

    Args:
        metadata: Table or view metadata.
        updating: Whether values are for an update instead of insertion.

    Returns:
        A values dictionary, or None if collection is cancelled.
    """

    values = {}

    foreign_keys = {
        fk["COLUMN_NAME"]: fk
        for fk in metadata["foreign_keys"]
    }

    for column in metadata["columns"]:
        name = column["COLUMN_NAME"]
        extra = column["EXTRA"].lower()

        if "auto_increment" in extra or "generated" in extra:
            continue

        if updating and name in metadata["primary_keys"]:
            continue

        required = (
            column["IS_NULLABLE"] == "NO"
            and column["COLUMN_DEFAULT"] is None
        )

        if name in foreign_keys:
            status, value = collect_foreign_key_value(
                foreign_keys[name],
                required,
                updating
            )
        else:
            status, value = collect_column_value(
                column,
                required,
                updating
            )

        if status == "cancel":
            return None

        if status == "value":
            values[name] = value

    return values


def read_records(table_name):
    """Retrieve and display all records from a database object.

    Args:
        table_name: Name of the table or view.
    """

    success, result = get_all_records(table_name)

    if success:
        display_records(result)
    else:
        print(result)


def search_table_records(table_name):
    """Prompt for and execute an exact or partial record search.

    Args:
        table_name: Name of the table or view.
    """

    success, metadata = get_table_metadata(table_name)

    if not success:
        print(metadata)
        return

    print("\nAvailable columns:")

    for column in metadata["columns"]:
        print(f"  - {column['COLUMN_NAME']}")

    column_name = input("\nEnter column name: ").strip()
    search_value = input("Enter search value: ").strip()

    if not search_value:
        print("Search value cannot be empty.")
        return

    print("\n1. Exact match")
    print("2. Partial match")

    choice = input("Select search type: ").strip()

    if choice not in ("1", "2"):
        print("Invalid selection.")
        return

    success, result = search_records(
        table_name,
        column_name,
        search_value,
        partial_match=(choice == "2")
    )

    if success:
        display_records(result)
    else:
        print(result)


#this function is used to execute an arbitrary SQL query provided by the user for more advanced usage.
def run_sql_query():
    """Prompt for and execute a read-only result-set SQL query."""

    print("\n--- SQL Query ---")
    print("Enter your SQL query. Type END on a new line to execute.")

    query_lines = []

    while True:
        line = input("SQL> ")

        if line.strip().upper() == "END":
            break

        query_lines.append(line)

    query = "\n".join(query_lines).strip()

    if not query:
        print("No SQL query entered.")
        return
    #call the execute_sql_query function to run the user's SQL query and display the results in a readable format, along with the execution time.
    success, result = execute_sql_query(query)

    if not success:
        print(f"\n{result}")
        return

    display_table(result["columns"], result["rows"])

    print(f"Execution time: {result['execution_time']:.6f} seconds")


#this function creates a new record while handling any necessary foreign key relationships.
def create_record(table_name):
    """Collect and insert a new record.

    Args:
        table_name: Name of the target base table.

    Returns:
        The generated primary-key value, or None if creation fails or is cancelled.
    """

    success, metadata = get_table_metadata(table_name)

    if not success:
        print(metadata)
        return None
    
    print(f"\nCreating a new record in {table_name}.")
    print("Auto-increment primary keys are generated by MySQL.")
    print("Leave optional fields blank to use their defaults or NULL.")
    print("Enter NULL explicitly to insert a NULL value where permitted.\n")

    values = collect_record_values(metadata)

    # Stop if the user cancels a required relationship selection.
    if values is None:
        print("Record creation cancelled.")
        return None

    if not values:
        print("No values were provided.")
        return None

    success, result = insert_record(table_name, values)

    if success:
        print(result["message"])

        inserted_id = result["inserted_id"]

        if inserted_id is not None:
            print(f"New record ID: {inserted_id}")

        # Return the generated ID so a child record can reference this parent.
        return inserted_id

    print(result)
    return None

#.this function selects an existing record for updating or deletion.
def select_existing_record(table_name, metadata, action):
    """Prompt the user to select a record for an update or deletion.

    Args:
        table_name: Name of the base table.
        metadata: Table metadata containing primary-key information.
        action: Description of the action, such as "update" or "delete".

    Returns:
        The selected primary-key value, or None if cancelled.
    """

    if len(metadata["primary_keys"]) != 1:
        print("A single-column primary key is required.")
        return None

    pk_column = metadata["primary_keys"][0]

    success, records = get_all_records(table_name)

    if not success:
        print(records)
        return None

    if not records:
        print(f"No records available in {table_name}.")
        return None

    print(f"\nSelect the record to {action}:")

    for index, record in enumerate(records, start=1):
        label = get_record_label(table_name, record)
        print(f"{index}. {label} ({pk_column}: {record[pk_column]})")

    print("0. Cancel")

    choice = input("\nSelect a record: ").strip()

    if choice == "0":
        return None

    if not choice.isdigit() or not 1 <= int(choice) <= len(records):
        print("Invalid selection.")
        return None

    return records[int(choice) - 1][pk_column]


#this function updates records while ensuring that primary keys remain unchanged and foreign key relationships are respected.
def update_existing_record(table_name):
    """Prompt for and apply changes to an existing record.

    Args:
        table_name: Name of the target base table.
    """

    success, metadata = get_table_metadata(table_name)

    if not success:
        print(metadata)
        return

    record_id = select_existing_record(table_name, metadata, "update")

    if record_id is None:
        return

    print("\nEnter new information for the fields you want to change.")
    print("Leave a field blank to keep its current information.")
    print("Record identification numbers are managed automatically by MySQL and cannot be changed.")
    print("Enter NULL only when you want to clear an optional field.\n")

    values = collect_record_values(metadata, updating=True)

    if values is None:
        print("Update cancelled.")
        return

    if not values:
        print("No changes were provided.")
        return

    success, result = update_record(table_name, record_id, values)

    print(result)


def remove_record(table_name):
    """Prompt for confirmation and delete an existing record.

    Args:
        table_name: Name of the target base table.
    """

    success, metadata = get_table_metadata(table_name)

    if not success:
        print(metadata)
        return

    record_id = select_existing_record(table_name, metadata, "delete")

    if record_id is None:
        return

    confirmation = input(
        f"\nAre you sure you want to delete record {record_id}? (y/n): "
    ).strip().lower()

    if confirmation != "y":
        print("Deletion cancelled.")
        return

    # MySQL foreign-key constraints prevent deletion of referenced parent rows.
    # The application does not cascade-delete dependent records.
    success, result = delete_record(table_name, record_id)

    print(result)


def select_database_object(objects, object_type):
    """Prompt the user to select a table or view.

    Args:
        objects: Dictionary containing "tables" and "views" lists.
        object_type: Object category to display.

    Returns:
        The selected object name, or None if cancelled or unavailable.
    """

    object_list = objects[object_type]

    if not object_list:
        print(f"\nNo {object_type} found.")
        return None

    print(f"\n--- Available {object_type.title()} ---")

    for index, name in enumerate(object_list, start=1):
        print(f"{index}. {name}")

    print("0. Back")

    choice = input("\nSelect an object: ").strip()

    if choice == "0":
        return None

    if not choice.isdigit() or not 1 <= int(choice) <= len(object_list):
        print("Invalid selection.")
        return None

    return object_list[int(choice) - 1]

# this function is used to display a CLI menu of operations whileallowing the user to perform CRUD operations or view the structure of the object.
def object_menu(object_name, object_type):
    """Display operations available for a selected database object.

    Args:
        object_name: Name of the selected table or view.
        object_type: Either "table" or "view".
    """

    actions = {
        "1": ("Read Records", read_records),
        "2": ("Search Records", search_table_records)
    }

    if object_type == "table":
        actions.update({
            "3": ("Create Record", create_record),
            "4": ("Update Record", update_existing_record),
            "5": ("Delete Record", remove_record),
            "6": ("View Table Structure", display_table_structure)
        })
    else:
        actions["3"] = ("View Structure", display_table_structure)

    while True:
        print(f"\n========== {object_name} ==========")

        for choice, (label, _) in actions.items():
            print(f"{choice}. {label}")

        print("0. Back to Main Menu")

        choice = input("\nSelect an operation: ").strip()

        if choice == "0":
            break

        if choice in actions:
            _, operation = actions[choice]
            operation(object_name)
        else:
            print("Invalid selection. Please try again.")


#this function is used to display a CLI menu specifically for database tables
def main():
    """Run the RegulaDB terminal application."""

    print("\n===================================")
    print("     REGULADB PRODUCT MANAGEMENT")
    print("===================================")

    while True:
        success, objects = get_database_objects()

        if not success:
            print(objects)
            return

        print("\n========== MAIN MENU ==========")
        print("1. Browse Tables")
        print("2. Browse Views")
        print("3. Inspect Database Objects")
        print("4. Execute SQL Query")
        print("0. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            table_name = select_database_object(objects, "tables")

            if table_name:
                object_menu(table_name, "table")

        elif choice == "2":
            view_name = select_database_object(objects, "views")

            if view_name:
                object_menu(view_name, "view")

        elif choice == "3":
            print("\nDatabase Tables:")

            for table in objects["tables"]:
                print(f"  - {table}")

            print("\nDatabase Views:")

            for view in objects["views"]:
                print(f"  - {view}")

        elif choice == "4":
            run_sql_query()


        elif choice == "0":
            print("\nExiting RegulaDB Product Management.Thank you and Goodbye!")
            break

        else:
            print("Invalid selection. Please try again.")


#this is the entry point of the script, which calls the main function to start the application when the script is executed directly.
if __name__ == "__main__":
    main()
