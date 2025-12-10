from langgraph.graph import StateGraph, END
from src.state import AgentState
from src.nodes import write_query, execute_query, check_safety
from dotenv import load_dotenv
from langgraph.checkpoint.memory import MemorySaver
load_dotenv()

memory = MemorySaver()

def should_continue(state: AgentState):
    error = state.get("error")
    retry_count = state.get("retry_count", 0)
    if error and retry_count<3:
        return "write_query"
    return END

def check_safety_result(state: AgentState):
    if (state.get("error")):
        return END
    else:
        return "execute_query"

workflow = StateGraph(AgentState)

workflow.add_node("write_query", write_query)
workflow.add_node("execute_query", execute_query)
workflow.add_node("check_safety", check_safety)

workflow.set_entry_point("write_query")
workflow.add_edge("write_query", "check_safety")

workflow.add_conditional_edges("execute_query", should_continue,{
    "write_query": "write_query",
    END: END
})

workflow.add_conditional_edges("check_safety", check_safety_result, {
    END: END,
    "execute_query":"execute_query"
})

# workflow.add_edge("execute_query", END)

app = workflow.compile(checkpointer=memory, interrupt_before=["execute_query"])

if __name__=="__main__":
    print("Starting Agent")
    initial_state = {
        "question": "What are the total sales for the 'Technology' category?", 
        "retry_count": 0,
        "error": None,
        "sql_query": None,
        "query_result": None
    }
    thread = {"configurable":{"thread_id":"1"}}
    
    for event in app.stream(initial_state, config=thread):
        pass

    current_state = app.get_state(thread)
    snapshot = current_state.values
    if (snapshot.get("error")):
        print(f"Safety error: {snapshot['error']}")
    else:
        print(f"Generated SQL {snapshot['sql_query']}")
        user_input = input("Do you authorize this query (y/n): ")
        if (user_input=="y"):
            print("Executing...")
            for event in app.stream(None, config=thread):
                pass
            final_state = app.get_state(thread).values
            if (final_state.get('error')):
                print(f"Error: {final_state.get('error')}")
            else:
                print(f"Result: {final_state.get("query_result")}")
        else:
            print("Execution cancelled by user")

