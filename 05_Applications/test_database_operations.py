#this script tests the functions in database_operations.py

from database import create_connection
from database_operations import (
    _get_object_type,
    get_database_objects,
    get_table_metadata,
    get_all_records,
    get_distinct_column_values,
    search_records,
    insert_record,
    update_record,
    delete_record
)

# Establish a connection to the database and create a cursor for executing queries, then 
connection = create_connection()
cursor = connection.cursor(dictionary=True)

print(_get_object_type(cursor, "product"))
print(_get_object_type(cursor, "vw_recall_monitoring"))
print(_get_object_type(cursor, "unknown_table"))

cursor.close()
connection.close()

# Test 1: Discover database objects
success, objects = get_database_objects()

if success:
    print("\nDATABASE OBJECTS")
    print("Base tables:", objects["tables"])
    print("Views:", objects["views"])
else:
    print(objects)


# Test 2: Inspect a table
success, metadata = get_table_metadata("regulatory_submission")

if success:
    print("\nTABLE METADATA")
    print("Table:", metadata["table_name"])
    print("Primary keys:", metadata["primary_keys"])

    print("\nColumns:")

    for column in metadata["columns"]:
        print(
            column["COLUMN_NAME"],
            column["COLUMN_TYPE"],
            column["IS_NULLABLE"],
            column["EXTRA"]
        )

    print("\nForeign keys:")

    for fk in metadata["foreign_keys"]:
        print(
            fk["COLUMN_NAME"],
            "->",
            fk["REFERENCED_TABLE_NAME"],
            fk["REFERENCED_COLUMN_NAME"]
        )
else:
    print(metadata)


# Test 3: Retrieve records
success, records = get_all_records("product")

if success:
    print("\nPRODUCT RECORDS")
    print("Total records:", len(records))

    for record in records[:5]:
        print(record)
else:
    print(records)

# Test 4: Get distinct values from a column in a table
def test_distinct_column_values():
    test_cases = [
        ("recall", "RecallClass"),
        ("recall", "RecallStatus")
    ]

    for table_name, column_name in test_cases:
        success, result = get_distinct_column_values(
            table_name,
            column_name
        )

        print(f"\n--- Test: {table_name}.{column_name} ---")

        if success:
            print("Success: True")
            print("Distinct values:", result)
        else:
            print("Success: False")
            print("Error:", result)


# Test 5: Insert a new product category
new_category = {
    "CategoryName": "Test Category - CREATE 20261118-1902", # create values need to be unique and different everytime, otherwise it will throw an error
    "Description": "Testing generic INSERT"
}

success, result = insert_record("product_category", new_category)

if success:
    print("\nCREATE TEST")
    print(result["message"])
    print("New CategoryID:", result["inserted_id"])
else:
    print(result)


# Test 6: Update an existing product category
category_id = 18

updated_values = {
    "CategoryName": "Test Category - UPDATED",
    "Description": "Testing generic UPDATE"
}

success, result = update_record(
    "product_category",
    category_id,
    updated_values
)

print("\nUPDATE TEST")
print(result)


# Test 7: Delete an existing product category
category_id = 16

success, result = delete_record(
    "product_category",
    category_id
)

print("\nDELETE TEST")
print(result)

# Test 8: Search for records in a table
# Test exact matching.
def test_search_exact():
    print("\n--- Test: Exact Search ---")

    success, result = search_records(
        "product_category",
        "CategoryName",
        "Prescription Medication"
    )

    if success:
        print(f"Found {len(result)} matching record(s).")
        for record in result:
            print(record)
    else:
        print(result)

# Test partial matching.
def test_search_partial():
    print("\n--- Test: Partial Search ---")

    success, result = search_records(
        "product_category",
        "CategoryName",
        "Prescription",
        partial_match=True
    )

    if success:
        print(f"Found {len(result)} matching record(s).")
        for record in result:
            print(record)
    else:
        print(result)

# Test invalid column name.
def test_search_invalid_column():
    print("\n--- Test: Invalid Column ---")

    success, result = search_records(
        "product_category",
        "InvalidColumn",
        "Prescription"
    )

    print(f"Success: {success}")
    print(f"Result: {result}")

# Run search tests.
if __name__ == "__main__":
    test_search_exact()
    test_search_partial()
    test_search_invalid_column()
    test_distinct_column_values()

