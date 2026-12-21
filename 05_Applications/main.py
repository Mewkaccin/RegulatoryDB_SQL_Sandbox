# Tkinter GUI for demonstrating the RegulaDB sandbox SQL query library.

import tkinter as tk
from tkinter import ttk, messagebox

from query_library import QUERY_LIBRARY
from database_operations import execute_sql_query, validate_sql_query
from query_description import describe_sql_query, suggest_sql_correction


INTERACTIVE_CATEGORY = "Interactive Input & Output"


# Main window
root = tk.Tk()
root.title("RegulaDB Sandbox - SQL Query Workbench")
root.geometry("1250x850")
root.minsize(950, 650)

root.columnconfigure(0, weight=1)
root.rowconfigure(4, weight=1)
root.rowconfigure(7, weight=2)

# Title
title_label = ttk.Label(
    root,
    text="RegulaDB Sandbox - SQL Query Workbench",
    font=("Arial", 18, "bold")
)
title_label.grid(row=0, column=0, padx=20, pady=(15, 10), sticky="w")

subtitle_label = ttk.Label(
    root,
    text="Explore and execute prepared SQL queries against the RegulaDB sandbox database."
)
subtitle_label.grid(row=1, column=0, padx=20, pady=(0, 12), sticky="w")

# Query selection
selection_frame = ttk.LabelFrame(root, text="Query Selection", padding=10)
selection_frame.grid(row=2, column=0, padx=20, pady=5, sticky="ew")
selection_frame.columnconfigure(1, weight=1)
selection_frame.columnconfigure(3, weight=2)

ttk.Label(selection_frame, text="Category:").grid(
    row=0, column=0, padx=(0, 8), pady=5, sticky="w"
)

category_var = tk.StringVar()
category_combo = ttk.Combobox(
    selection_frame,
    textvariable=category_var,
    state="readonly"
)
category_combo.grid(row=0, column=1, padx=(0, 20), pady=5, sticky="ew")

query_label = ttk.Label(selection_frame, text="Query:")
query_label.grid(
    row=0, column=2, padx=(0, 8), pady=5, sticky="w"
)

query_var = tk.StringVar()
query_combo = ttk.Combobox(
    selection_frame,
    textvariable=query_var,
    state="readonly"
)
query_combo.grid(row=0, column=3, pady=5, sticky="ew")

# Description
description_frame = ttk.LabelFrame(root, text="Query Description", padding=10)
description_frame.grid(row=3, column=0, padx=20, pady=5, sticky="ew")

description_label = ttk.Label(
    description_frame,
    text="Select a query to view its description.",
    wraplength=1150,
    justify="left"
)
description_label.pack(fill="x")

# SQL editor
editor_frame = ttk.LabelFrame(root, text="SQL Editor", padding=10)
editor_frame.grid(row=4, column=0, padx=20, pady=5, sticky="nsew")
editor_frame.columnconfigure(0, weight=1)
editor_frame.rowconfigure(0, weight=1)

sql_editor = tk.Text(
    editor_frame,
    height=13,
    wrap="none",
    font=("Consolas", 10),
    undo=True
)
sql_editor.grid(row=0, column=0, sticky="nsew")

editor_y_scrollbar = ttk.Scrollbar(
    editor_frame,
    orient="vertical",
    command=sql_editor.yview
)
editor_y_scrollbar.grid(row=0, column=1, sticky="ns")

editor_x_scrollbar = ttk.Scrollbar(
    editor_frame,
    orient="horizontal",
    command=sql_editor.xview
)
editor_x_scrollbar.grid(row=1, column=0, sticky="ew")

sql_editor.configure(
    yscrollcommand=editor_y_scrollbar.set,
    xscrollcommand=editor_x_scrollbar.set
)

# Action buttons
button_frame = ttk.Frame(root)
button_frame.grid(row=5, column=0, padx=20, pady=8, sticky="ew")

# Results
results_frame = ttk.LabelFrame(root, text="Query Results", padding=10)
results_frame.grid(row=7, column=0, padx=20, pady=(5, 10), sticky="nsew")
results_frame.columnconfigure(0, weight=1)
results_frame.rowconfigure(0, weight=1)

result_table = ttk.Treeview(
    results_frame,
    show="headings",
    height=12
)
result_table.grid(row=0, column=0, sticky="nsew")

results_y_scrollbar = ttk.Scrollbar(
    results_frame,
    orient="vertical",
    command=result_table.yview
)
results_y_scrollbar.grid(row=0, column=1, sticky="ns")

results_x_scrollbar = ttk.Scrollbar(
    results_frame,
    orient="horizontal",
    command=result_table.xview
)
results_x_scrollbar.grid(row=1, column=0, sticky="ew")

result_table.configure(
    yscrollcommand=results_y_scrollbar.set,
    xscrollcommand=results_x_scrollbar.set
)

# Execution information
status_frame = ttk.Frame(root)
status_frame.grid(row=8, column=0, padx=20, pady=(0, 12), sticky="ew")
status_frame.columnconfigure(0, weight=1)

row_count_label = ttk.Label(status_frame, text="Rows returned: —")
row_count_label.grid(row=0, column=0, sticky="w")

execution_time_label = ttk.Label(status_frame, text="Execution time: —")
execution_time_label.grid(row=0, column=1, sticky="e")


def clear_results():
    """Remove the previous result set from the table."""
    result_table.delete(*result_table.get_children())
    result_table["columns"] = ()
    row_count_label.config(text="Rows returned: —")
    execution_time_label.config(text="Execution time: —")


def display_results(result):
    """Display query columns and rows in the results table."""
    clear_results()

    columns = result["columns"]
    rows = result["rows"]

    result_table["columns"] = columns

    for column in columns:
        result_table.heading(column, text=column)
        result_table.column(column, width=150, minwidth=90, anchor="w", stretch=True)

    for row in rows:
        values = tuple("NULL" if value is None else str(value) for value in row)
        result_table.insert("", "end", values=values)

    row_count_label.config(text=f"Rows returned: {result['row_count']}")
    execution_time_label.config(
        text=f"Execution time: {result['execution_time']:.4f} seconds"
    )


def load_selected_query(event=None):
    """Load the selected query description and SQL into the editor."""
    category_name = category_var.get()
    query_name = query_var.get()

    if (
        not category_name
        or category_name == INTERACTIVE_CATEGORY
        or not query_name
    ):
        return

    query_info = QUERY_LIBRARY[category_name]["queries"][query_name]

    description_label.config(text=query_info["description"])

    sql_editor.delete("1.0", tk.END)
    sql_editor.insert("1.0", query_info["sql"].strip())

    clear_results()


def update_query_list(event=None):
    """Update available queries when the category changes."""
    category_name = category_var.get()

    if not category_name:
        return

    if category_name == INTERACTIVE_CATEGORY:
        query_label.config(text="Input:")
        query_combo.configure(state="disabled")
        query_combo["values"] = ()
        query_var.set("Free SQL input")
        editor_frame.configure(text="Interactive SQL Input")
        description_frame.configure(text="Interactive Description & Suggestions")
        description_label.config(
            text="Enter a SQL query, then choose Describe Query or Run Query."
        )
        sql_editor.configure(state="normal")
        sql_editor.delete("1.0", tk.END)
        clear_results()
        results_frame.configure(text="Interactive Query Results")
        describe_button.pack(side="left", padx=(0, 8), before=clear_button)
        return

    query_label.config(text="Query:")
    query_combo.configure(state="readonly")
    editor_frame.configure(text="SQL Editor")
    description_frame.configure(text="Query Description")
    results_frame.configure(text="Query Results")
    describe_button.pack_forget()

    query_names = list(QUERY_LIBRARY[category_name]["queries"])
    query_combo["values"] = query_names

    if query_names:
        query_var.set(query_names[0])
        load_selected_query()


def run_query():
    """Execute the SQL currently displayed in the editor."""
    query = sql_editor.get("1.0", "end-1c").strip()

    if not query:
        messagebox.showwarning("Empty Query", "Please select or enter a SQL query.")
        return

    success, result = execute_sql_query(query)

    if not success:
        if category_var.get() == INTERACTIVE_CATEGORY:
            clear_results()
            description_label.config(text=f"Query execution failed: {result}")
        else:
            messagebox.showerror("SQL Execution Error", result)
        return

    display_results(result)


def describe_query():
    """Validate and describe the SQL currently displayed in the editor."""
    if category_var.get() != INTERACTIVE_CATEGORY:
        return

    query = sql_editor.get("1.0", "end-1c").strip()
    clear_results()

    success, result = validate_sql_query(query)
    if not success:
        suggestion = suggest_sql_correction(query, result)
        description_label.config(text=f"{result}\n\nSuggestion: {suggestion}")
        return

    description_label.config(text=describe_sql_query(query))


def clear_editor():
    """Clear the SQL editor and previous results."""
    sql_editor.delete("1.0", tk.END)
    if category_var.get() == INTERACTIVE_CATEGORY:
        description_label.config(
            text="Input cleared. Enter a query, then choose Describe Query or Run Query."
        )
    else:
        description_label.config(text="SQL editor cleared.")
    clear_results()


run_button = ttk.Button(
    button_frame,
    text="Run Query",
    command=run_query
)
run_button.pack(side="left", padx=(0, 8))

describe_button = ttk.Button(
    button_frame,
    text="Describe Query",
    command=describe_query
)
describe_button.pack(side="left", padx=(0, 8))

clear_button = ttk.Button(
    button_frame,
    text="Clear Editor",
    command=clear_editor
)
clear_button.pack(side="left")
describe_button.pack_forget()

# Connect selection events
category_combo.bind("<<ComboboxSelected>>", update_query_list)
query_combo.bind("<<ComboboxSelected>>", load_selected_query)

# Load the first category and query
categories = list(QUERY_LIBRARY) + [INTERACTIVE_CATEGORY]
category_combo["values"] = categories

if categories:
    category_var.set(categories[0])
    update_query_list()

root.mainloop()
