import re

def parse_error_message(raw_error: str) -> str:
    # Handle common SQL syntax errors
    if "did not generate a valid SQL query" in raw_error.lower():
        return raw_error
    if "syntax error" in raw_error.lower():
        return "There was a syntax error in the generated SQL. Please try rephrasing your question."

    if "relation" in raw_error.lower() and "does not exist" in raw_error.lower():
        match = re.search(r'relation "(.*?)" does not exist', raw_error)
        table = match.group(1) if match else "unknown"
        return f"The table \"{table}\" does not exist in the database."

    if "column" in raw_error.lower() and "does not exist" in raw_error.lower():
        match = re.search(r'column "(.*?)" does not exist', raw_error)
        column = match.group(1) if match else "unknown"
        return f"The column \"{column}\" does not exist in the database."

    if "permission denied" in raw_error.lower():
        return "Permission denied. The database user may not have access to perform this operation."

    if "i'm sorry" in raw_error.lower() or "i cannot" in raw_error.lower():
        return "The assistant wasn't able to generate a valid SQL query. Try asking in a different way."

    # Fallback
    return "An error occurred while processing your request. Please try again."
