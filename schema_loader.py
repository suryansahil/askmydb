from db import get_connection

def load_schema():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
    """)
    rows = cursor.fetchall()

    schema = {}
    for table, column, dtype in rows:
        if table not in schema:
            schema[table] = []
        schema[table].append(f"{column} ({dtype})")

    schema_text = ""
    for table, columns in schema.items():
        schema_text += f"Table: {table}\nColumns: {', '.join(columns)}\n\n"

    return schema_text
