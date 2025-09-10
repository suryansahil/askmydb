from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sql_generator import generate_sql_and_run, get_schema
from dotenv import load_dotenv
from utils import parse_error_message
load_dotenv()

app = FastAPI(
    title="Ask My Database",
    version="1.0",
    description="Ask questions in natural language and get SQL results from PostgreSQL.",
    contact={
        "name": "Surya Srivastava",
        "url": "https://gitlab.com/suryansahil"
    }
)


class QueryRequest(BaseModel):
    question: str = Field(..., example="List all customers who placed orders in the last 30 days.")


class QueryResponse(BaseModel):
    sql: str
    result: list | None = None
    columns: list[str] | None = None
    message: str | None = None
    error: str | None = None


@app.post("/query", response_model=QueryResponse, summary="Ask a question in plain English")
async def ask_database(request: QueryRequest):
    try:
        schema = get_schema()
        if schema.startswith("Error"):
            raise HTTPException(status_code=500, detail=schema)

        response = generate_sql_and_run(schema, request.question)

        if "error" in response:
            user_friendly_error = parse_error_message(response["error"])
            return {
                "sql": response.get("sql"),
                "error": user_friendly_error
            }

        return {
            "sql": response.get("sql"),
            "result": response.get("rows"),
            "columns": response.get("columns"),
            "message": response.get("message"),
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
