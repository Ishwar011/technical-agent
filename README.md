# Technical AI Agent

## Overview

Technical AI Agent is a FastAPI-based application powered by Groq LLM that assists developers with technical tasks such as error analysis, code generation, SQL generation, schema understanding, and SQL validation.

The system follows an agent-based architecture where user requests are analyzed and routed to the appropriate tool automatically.

---

## Features

### Error Analysis

* Analyzes programming errors and exceptions.
* Provides diagnosis and possible solutions.

### Code Generation

* Generates production-ready Python code based on user requirements.

### SQL Generation

* Converts natural language requests into SQL queries.

### Schema Reader

* Reads Prisma schema files and extracts tables and columns.

### SQL Validation

* Validates generated SQL queries.
* Prevents unsafe operations such as DROP statements.

### Agent Routing

* Automatically identifies user intent.
* Selects the appropriate tool for execution.

### Evaluation Layer

* Evaluates generated responses.
* Provides response score and feedback.

### Logging Layer

* Stores query history and selected tools.
* Maintains execution logs for monitoring and debugging.

---

## Architecture

User Query
↓
FastAPI API
↓
Agent Layer
↓
Tool Selection
├── Explain Error
├── Generate Code
├── Generate SQL
├── Read Schema
└── Validate SQL
↓
Evaluation Layer
↓
Logging Layer
↓
Response

---

## Project Structure

agent.code_technical/

├── api.py

├── agent.py

├── config.py

├── evaluation.py

├── logger.py

├── utils_llm.py

├── README.md

├── requirements.txt

├── sample.prisma

├── agent_logs.txt

├── .env

├── .gitignore

│

├── schemas/

│   ├── **init**.py

│   ├── input.py

│   └── output.py

│

├── tools/

│   ├── **init**.py

│   ├── explain_error.py

│   ├── generate_code.py

│   ├── generate_sql.py

│   ├── read_schema.py

│   └── validate_sql.py

│

├── prompts/

│   └── system.py

│

├── tests/

│   ├── **init**.py

│   ├── test_agent.py

│   ├── test_error.py

│   ├── test_evaluation.py

│   ├── test_generate_code.py

│   ├── test_groq.py

│   ├── test_schema.py

│   ├── test_setup.py

│   ├── test_sql.py

│   ├── test_tools.py

│   └── test_validate.py


---

## Technologies Used

* Python
* FastAPI
* Groq LLM
* Swagger UI
* AsyncIO
* JSON
* SQL

---

## API Endpoints

### GET /

Health Check Endpoint

### POST /explain-error

Analyzes programming errors and returns diagnosis.

### POST /generate-code

Generates Python code from user requirements.

### POST /generate-sql

Generates SQL queries from natural language instructions.

### POST /read-schema

Reads and parses Prisma schema files.

### POST /agent

Main agent endpoint that automatically selects and executes the appropriate tool.

---

## Workflow

1. User submits a request.
2. Agent analyzes the request.
3. Agent identifies the required tool.
4. Selected tool processes the request.
5. Response is evaluated.
6. Query is logged.
7. Final response is returned to the user.

---

## Running the Project

### Create Virtual Environment

python -m venv venv

### Activate Environment

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

### Run FastAPI Server

uvicorn api:app --reload

### Open Swagger UI

http://127.0.0.1:8000/docs

---

## Sample Agent Requests

### Error Analysis

{
"query": "Explain this error: TypeError unsupported operand type"
}

### Code Generation

{
"query": "Create a FastAPI login endpoint"
}

### SQL Generation

{
"query": "Generate SQL query for KPI data"
}

### Schema Reading

{
"query": "Read schema"
}

---

## Future Enhancements

* Multi-agent architecture
* Advanced tool chaining
* Database integration
* RAG (Retrieval-Augmented Generation)
* Vector database support
* LLM-based evaluation
* User authentication and authorization
* Conversation memory

---

## Author

Rushita Mahajan

Trainee AI/ML Engineer
