# sql_generator.py

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableSequence
from pathlib import Path
from dotenv import load_dotenv
from db import get_connection, release_connection
import re
load_dotenv()

PROMPT_PATH = Path(__file__).parent / "prompts" / "sql_prompt.txt"
with open(PROMPT_PATH, "r") as f:
    prompt_text = f.read()

prompt_template = PromptTemplate(
    input_variables=["schema", "question"],
    template=prompt_text
)

llm = ChatOpenAI(
    temperature=0,
    model="gpt-4", 
)

chain: RunnableSequence = prompt_template | llm

# === Generate SQL ===
def generate_sql(schema: str, question: str) -> str:
    result = chain.invoke({"schema": schema, "question": question})
    return result.content.strip()

def is_valid_sql(sql: str) -> bool:
    # Basic check: SQL should start with SELECT, INSERT, UPDATE, DELETE, etc.
    return bool(re.match(r"^\s*(SELECT|INSERT|UPDATE|DELETE|WITH)\b", sql, re.IGNORECASE))


# === Run the SQL ===
def generate_sql_and_run(schema: str, question: str) -> dict:
    sql_query = generate_sql(schema, question)
    if not is_valid_sql(sql_query):
        return {
            "sql": sql_query,
            "error": "The assistant did not generate a valid SQL query. Try rephrasing your question."
        }
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(sql_query)

        if cursor.description:
            columns = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()
            result = {
                "sql": sql_query,
                "columns": columns,
                "rows": rows
            }
        else:
            conn.commit()
            result = {
                "sql": sql_query,
                "message": "Query executed successfully."
            }

    except Exception as e:
        result = {
            "sql": sql_query,
            "error": str(e)
        }

    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            release_connection(conn)

    return result


# === Load Schema Dynamically ===
def get_schema() -> str:
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            AND table_type = 'BASE TABLE';
        """)
        tables = cursor.fetchall()

        schema_str = ""
        for (table_name,) in tables:
            cursor.execute("""
                SELECT column_name, data_type
                FROM information_schema.columns
                WHERE table_name = %s
                ORDER BY ordinal_position;
            """, (table_name,))
            columns = cursor.fetchall()
            schema_str += f"Table: {table_name}\n"
            schema_str += "Columns: " + ", ".join(f"{col} ({dtype})" for col, dtype in columns) + "\n\n"

        return schema_str.strip()

    except Exception as e:
        return f"Error loading schema: {str(e)}"

    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            release_connection(conn)
