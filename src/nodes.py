from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from src.state import AgentState
import os 
from dotenv import load_dotenv
load_dotenv()

db_url = os.getenv("DATABASE_URL")

db = SQLDatabase.from_uri(db_url)
llm = ChatGroq(temperature=0, model="llama-3.3-70b-versatile", api_key = os.getenv("GROQ_API_KEY"))


def write_query(state: AgentState) -> dict:
    question = state["question"]
    schema = db.get_table_info()
    error = state.get("error")
    if error:
        print(f"retrying error: {error}")
        prompt = f"""
        You are an expert SQL engineer, and you wrote a query that failed
        Database Schema:
        {schema}
        Original Question: {question}
        Previous Query: {state['sql_query']}
        Error Message: {error}
        Return ONLY the raw SQL query. Do not use markdown formatting.
        """
    else:
        prompt = f"""
        You are an expert SQL engineer, given the database schema and a user question, write the correct SQL query to answer the question.
        Only return the SQL query, do not return any explanations or markdown code blocks.
        Database Schema:
        {schema}
        User Question: {question}
        """
    response = llm.invoke(prompt)
    return {"sql_query": response.content.strip()}

def execute_query(state: AgentState) -> dict:
    query = state["sql_query"]
    try:
        result = db.run(query)
        return {"query_result": result, "error": None}
    except Exception as e:
        {"error": str(e), "query_result": None}
    
def check_safety(state: AgentState) -> dict:
    query = state['sql_query']
    dangerous_keywords = ["DELETE", "DROP", "UPDATE", "INSERT", "ALTER", "TRUNCATE"]
    for keyword in dangerous_keywords:
        if keyword in query:
            return {"error": f"Security Alert: Dangerous keyword '{keyword}' detected. Request denied."}
    return {"error":None}
