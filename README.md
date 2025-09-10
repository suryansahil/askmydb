# 🧠 Natural Language to SQL Generator

This project uses **LangChain** and **OpenAI GPT-4o** to convert natural language questions into SQL queries based on a provided database schema.

---

## 🚀 Features

- ✅ Converts plain-English questions into SQL
- ✅ Uses your database schema as context
- ✅ Gracefully rejects questions unrelated to the schema
- ✅ Powered by OpenAI's `gpt-4o` model and LangChain

---

## 📁 Project Structure
```
.
├── prompts/
│   └── sql_prompt.txt       # Prompt template used by the LLM
├── sql_generator.py         # Core SQL generation logic
├── schema_loader.py         # Loads schema from the database
├── utils.py                 # Helper functions (e.g., error parsing)
├── main.py                  # FastAPI app entry point
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```
```

---

## 📦 Requirements

- Python 3.8+
- OpenAI API key

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Setup

1. **Set your OpenAI API key and database credentials**:

create a `.env` file in the project root:
```env
OPENAI_API_KEY=your-api-key-here
DB_HOST=
DB_PORT=
DB_NAME=
DB_USER=
DB_PASSWORD=
```

## ⚡ Running the FastAPI Server
Start the FastAPI app:
```bash
uvicorn main:app --reload
```
The API will be available at:  
👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)  
Interactive API docs:  
👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🧠 Using the SQL Generator

Here’s how you can use the generator in your own Python script.

### ✅ Step 1: Define Your Schema

```python
schema = """
Table: customers
Columns: id, name, email, signup_date

Table: orders
Columns: id, customer_id, product_id, order_date, total_amount
"""
```

### ✅ Step 2: Ask a Question

```python
question = "What are the total sales per customer?"
```

### ✅ Step 3: Generate SQL

```python
from sql_generator import generate_sql

sql = generate_sql(schema, question)
print(sql)
```

### ✅ Output

```sql
SELECT c.name, SUM(o.total_amount) AS total_sales
FROM customers c
JOIN orders o ON c.id = o.customer_id
GROUP BY c.name;
```

---

## 📄 Prompt Template (`prompts/sql_prompt.txt`)

Your prompt template should look like this:

```txt
You are an AI assistant that generates SQL queries ONLY based on the given schema.

If the question cannot be answered using the schema, respond with:
"I'm sorry, but I can only answer questions based on the provided database schema."

Schema:
{schema}

Question:
{question}

SQL:
```

---

## ❗ Notes

- The model will only answer questions that relate to the provided schema.
- For best results, keep schema clean and questions clear.
- You can extend the logic to validate or execute SQL using your database engine (e.g., SQLite, PostgreSQL).

---

## 🧪 Example: Invalid Question

**Input:**

```python
question = "Who won the last World Cup?"
```

**Output:**

```
I'm sorry, but I can only answer questions based on the provided database schema.
```

---

## 📬 Contact

Feel free to open an issue or pull request with suggestions or improvements!

---
