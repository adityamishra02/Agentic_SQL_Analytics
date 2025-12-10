from typing import TypedDict, Optional
class AgentState(TypedDict):
    question: str
    sql_query: Optional[str]
    query_result: Optional[str]
    error: Optional[str]
    retry_count: int