import re


def _tokenize_sql(statement):
    """Return SQL words and structural symbols, ignoring comments and literals."""

    tokens = []
    index = 0
    depth = 0

    while index < len(statement):
        char = statement[index]

        if char.isspace():
            index += 1
            continue
        if statement.startswith("--", index) or char == "#":
            newline = statement.find("\n", index)
            index = len(statement) if newline == -1 else newline + 1
            continue
        if statement.startswith("/*", index):
            comment_end = statement.find("*/", index + 2)
            index = len(statement) if comment_end == -1 else comment_end + 2
            continue
        if char in ("'", '"'):
            quote = char
            index += 1
            while index < len(statement):
                if statement[index] == "\\":
                    index += 2
                elif statement[index] == quote:
                    if (
                        index + 1 < len(statement)
                        and statement[index + 1] == quote
                    ):
                        index += 2
                    else:
                        index += 1
                        break
                else:
                    index += 1
            continue
        if char == "`":
            start = index + 1
            end = statement.find("`", start)
            if end == -1:
                end = len(statement)
                index = end
            else:
                index = end + 1
            tokens.append(
                (statement[start:end], start - 1, index, depth, "identifier")
            )
            continue
        if char.isalnum() or char in ("_", "$"):
            start = index
            index += 1
            while (
                index < len(statement)
                and (statement[index].isalnum() or statement[index] in ("_", "$"))
            ):
                index += 1
            tokens.append((statement[start:index], start, index, depth, "word"))
            continue
        if char in "(),.":
            token_depth = max(0, depth - 1) if char == ")" else depth
            tokens.append((char, index, index + 1, token_depth, "symbol"))
            if char == "(":
                depth += 1
            elif char == ")":
                depth = max(0, depth - 1)
        index += 1

    return tokens


def _table_name_after(tokens, index):
    index += 1
    if index >= len(tokens) or tokens[index][4] not in ("word", "identifier"):
        return None

    name = tokens[index][0]
    index += 1
    while (
        index + 1 < len(tokens)
        and tokens[index][0] == "."
        and tokens[index + 1][4] in ("word", "identifier")
    ):
        name += "." + tokens[index + 1][0]
        index += 2
    return name


def _natural_join(items):
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} and {items[1]}"
    return f"{', '.join(items[:-1])}, and {items[-1]}"


def _fallback_description():
    return (
        "This query uses advanced SQL features. It retrieves and displays "
        "results, but this summary only covers common SELECT clauses."
    )


def describe_sql_query(query):
    """Summarize common SELECT clauses; use a safe fallback for advanced SQL."""

    statement = query.strip().rstrip(";").strip()
    tokens = _tokenize_sql(statement)
    if not tokens or tokens[0][0].upper() != "SELECT":
        return _fallback_description()

    if any(
        token[0].upper() in (
            "WITH",
            "UNION",
            "INTERSECT",
            "EXCEPT",
            "OVER",
            "ROLLUP",
            "CUBE",
            "GROUP_CONCAT",
        )
        or (token[0].upper() == "SELECT" and token[3] > 0)
        for token in tokens
    ):
        return _fallback_description()

    top_level_tokens = [token for token in tokens if token[3] == 0]
    select_index = next(
        index
        for index, token in enumerate(top_level_tokens)
        if token[0].upper() == "SELECT"
    )
    from_index = next(
        (
            index
            for index, token in enumerate(
                top_level_tokens[select_index + 1 :],
                start=select_index + 1,
            )
            if token[0].upper() == "FROM"
        ),
        None,
    )
    main_table = (
        _table_name_after(top_level_tokens, from_index)
        if from_index is not None
        else None
    )

    projection_start = top_level_tokens[select_index][2]
    projection_end = (
        top_level_tokens[from_index][1]
        if from_index is not None
        else len(statement)
    )
    raw_projection = statement[projection_start:projection_end]
    projection_start += len(raw_projection) - len(raw_projection.lstrip())
    projection = raw_projection.strip()
    distinct_match = re.match(
        r"^(DISTINCT|ALL)\b\s*",
        projection,
        re.IGNORECASE,
    )
    distinct = bool(
        distinct_match and distinct_match.group(1).upper() == "DISTINCT"
    )
    if distinct_match:
        projection_start += distinct_match.end()
        projection = projection[distinct_match.end() :]

    if projection == "*" or re.fullmatch(
        r"[\w$]+(?:\.[\w$]+)*\.\*",
        projection,
    ):
        selected_fields = "everything"
    else:
        selected_fields = "the selected fields"
        separators = [
            token[1]
            for token in tokens
            if token[0] == ","
            and token[3] == 0
            and projection_start < token[1] < projection_end
        ]
        field_expressions = []
        field_start = projection_start
        for separator in separators:
            field_expressions.append(statement[field_start:separator].strip())
            field_start = separator + 1
        field_expressions.append(statement[field_start:projection_end].strip())

        field_names = []
        for expression in field_expressions:
            alias = re.search(
                r"\bAS\s+(`[^`]+`|[\w$]+)\s*$",
                expression,
                re.IGNORECASE,
            )
            if alias:
                field_names.append(alias.group(1).strip("`"))
            elif re.fullmatch(
                r"`?[\w$]+`?(?:\s*\.\s*`?[\w$]+`?)*",
                expression,
            ):
                field_names.append(expression.split(".")[-1].strip().strip("`"))
            else:
                field_names = []
                break

        if field_names and len(field_names) <= 3:
            selected_fields = _natural_join(field_names)

    if main_table:
        if selected_fields == "everything":
            description = (
                f"Select everything from the {main_table} table and display "
                "the matching rows."
            )
        else:
            description = (
                f"Select {selected_fields} from the {main_table} table and "
                "display the matching rows."
            )
    else:
        description = f"Return {selected_fields}."

    details = []
    joins = []
    for index, token in enumerate(top_level_tokens):
        if token[0].upper() != "JOIN":
            continue
        table_name = _table_name_after(top_level_tokens, index)
        if table_name:
            join_words = []
            previous = index - 1
            while (
                previous >= 0
                and top_level_tokens[previous][0].upper()
                in ("LEFT", "RIGHT", "FULL", "INNER", "CROSS", "NATURAL", "OUTER")
            ):
                join_words.append(top_level_tokens[previous][0].upper())
                previous -= 1
            join_type = " ".join(reversed(join_words))
            join_description = (
                f"{join_type} JOIN to include {table_name}"
                if join_type
                else f"JOIN with {table_name}"
            )
            if join_description not in joins:
                joins.append(join_description)
    if joins:
        details.append(_natural_join(joins))

    words = [
        token[0].upper()
        for token in top_level_tokens
        if token[4] == "word"
    ]
    if distinct:
        details.append("remove duplicate result rows")
    if "WHERE" in words:
        details.append("filter rows using the WHERE condition")
    if any(
        words[index : index + 2] == ["GROUP", "BY"]
        for index in range(len(words) - 1)
    ):
        details.append("group rows for aggregation")
    if "HAVING" in words:
        details.append("filter grouped results using HAVING")
    if any(
        words[index : index + 2] == ["ORDER", "BY"]
        for index in range(len(words) - 1)
    ):
        details.append("sort the results")
    if "LIMIT" in words:
        details.append("limit the number of returned rows")

    aggregate_functions = {"COUNT", "SUM", "AVG", "MIN", "MAX"}
    if any(
        token[0].upper() in aggregate_functions
        and index + 1 < len(tokens)
        and tokens[index + 1][0] == "("
        for index, token in enumerate(tokens)
    ):
        details.append("calculate aggregate values")

    if details:
        description += " It will " + "; ".join(details) + "."
    return description


def suggest_sql_correction(query, error):
    """Suggest a safe correction for known schema mistakes without editing input."""

    if re.search(
        r"unknown column\s+['`]manufacturer\.categoryid['`]",
        error,
        re.IGNORECASE,
    ):
        corrected_query = re.sub(
            r"\bproduct\s*\.\s*categoryid\s*=\s*manufacturer\s*\.\s*categoryid\b",
            "product.ManufacturerID = manufacturer.ManufacturerID",
            query,
            flags=re.IGNORECASE,
        )
        if corrected_query != query:
            return (
                "The product and manufacturer tables are related by "
                "ManufacturerID. Suggested query (review and apply it yourself):\n"
                f"{corrected_query}"
            )

    return (
        "Check the table and column names and verify that the JOIN uses "
        "columns that exist in both tables. Your input has not been changed."
    )
