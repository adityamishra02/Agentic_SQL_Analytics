# Safe-SQL: Agentic Analytics Platform 🛡️🤖

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![LangGraph](https://img.shields.io/badge/Orchestration-LangGraph-orange)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-336791)
![Llama-3](https://img.shields.io/badge/Model-Llama--3--70b-green)

A **Self-Healing, Human-in-the-Loop AI Agent** that converts natural language into secure, executable SQL queries. Designed to democratize data access while preventing database corruption through deterministic guardrails.

## 🚀 Key Features

* **Multi-Agent Architecture:** Decouples logic into distinct "Writer", "Safety", and "Executor" agents using **LangGraph**.
* **Self-Healing Workflow:** If a generated SQL query fails (e.g., "Column not found"), the agent captures the database error, analyzes the schema, and **automatically rewrites the query** without human intervention.
* **Security Guardrails:** Implements a deterministic middleware layer that intercepts high-risk commands (`DELETE`, `DROP`, `TRUNCATE`) and enforces **Human-in-the-Loop** approval before execution.
* **Cloud-Native ETL:** Includes a custom ETL pipeline using **Pandas** and **SQLAlchemy** to ingest raw CSV data (10k+ rows) into a live **Neon.tech PostgreSQL** database.

## 🏗️ System Architecture

The system operates as a **State Graph** where data flows between nodes based on conditional logic:

`User Request` $\to$ `SQL Writer` $\to$ `Safety Check` $\to$ `(If Safe)` $\to$ `Executor` $\to$ `Result`

* **Loop 1 (Self-Correction):** `Executor` (Error) $\to$ `SQL Writer` (Retry)
* **Loop 2 (Safety):** `Safety Check` (High Risk) $\to$ `Human Approval` $\to$ `Executor`

## 🛠️ Tech Stack

* **Core Logic:** Python, LangChain, LangGraph
* **LLM Inference:** Llama-3-70b (via Groq API for <500ms latency)
* **Database:** PostgreSQL (Cloud-hosted on Neon.tech)
* **Data Engineering:** Pandas, SQLAlchemy, Psycopg2

## ⚡ Quick Start

### 1. Clone the Repository
```bash
git clone [https://github.com/adityamishra02/Agentic-SQL-Analytics.git](https://github.com/adityamishra02/Agentic-SQL-Analytics.git)
cd Agentic-SQL-Analytics
