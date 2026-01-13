from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_core.messages import HumanMessage
from src.state import AgentState
from src.model import get_runnable, tools

def get_graph(model_name="gemini-1.5-flash"):
    # Get the runnable (it will pick up the current env key)
    runnable = get_runnable(model_name)
    
    # Define the Agent Node
    def agent_node(state: AgentState):
        """
        Invokes the model to generate a response (AIMessage).
        The AIMessage might contain tool_calls or just text.
        """
        messages = state["messages"]
        result = runnable.invoke(messages)
        return {"messages": [result]}

    # Define the Tools Node
    tool_node = ToolNode(tools)

    # Define conditional logic for edges
    def should_continue(state: AgentState):
        messages = state["messages"]
        last_message = messages[-1]
        
        if last_message.tool_calls:
            return "tools"
        return END

    # Build the Graph
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", tool_node)

    # Set entry point
    workflow.set_entry_point("agent")

    # Add edges
    workflow.add_conditional_edges(
        "agent",
        should_continue,
        {
            "tools": "tools",
            END: END
        }
    )

    # From tools, we always go back to agent
    workflow.add_edge("tools", "agent")

    # Compile the graph
    return workflow.compile()
