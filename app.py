import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables FIRST
load_dotenv()

from langchain_core.messages import HumanMessage
from src.graph import get_graph

st.set_page_config(page_title="Financial AI Agent", page_icon="📈")

st.title("📈 Autonomous Stock Research Agent")
st.markdown("Enter a stock ticker to get a comprehensive investment report.")

# Sidebar for API Keys (Optional overrides)
with st.sidebar:
    st.header("Settings")
    google_key = st.text_input("Google API Key", type="password")
    tavily_key = st.text_input("Tavily API Key", type="password")
    
    if google_key:
        os.environ["GOOGLE_API_KEY"] = google_key
    if tavily_key:
        os.environ["TAVILY_API_KEY"] = tavily_key

    st.markdown("---")
    
    # Dynamic Model Selection
    model_options = [
        "gemini-1.5-flash", "gemini-1.5-flash-latest", "gemini-pro"
    ]
    
    # Try to fetch actual available models
    api_key_for_list = None
    if google_key:
        api_key_for_list = google_key
    elif os.environ.get("GOOGLE_API_KEY"):
        api_key_for_list = os.environ.get("GOOGLE_API_KEY")
        
    if api_key_for_list:
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key_for_list)
            models = list(genai.list_models())
            # Filter for content generation models and extract clean names
            fetched_models = [m.name.replace("models/", "") for m in models if "generateContent" in m.supported_generation_methods]
            if fetched_models:
                model_options = sorted(fetched_models)
        except Exception as e:
            st.sidebar.warning(f"Could not fetch models: {e}")

    model_name = st.selectbox("Select Gemini Model", model_options, index=0)

# 2. Ticker Autocomplete (Popular Stocks)
st.subheader("Select or Enter Stock Ticker")
popular_tickers = [
    "AAPL", "NVDA", "MSFT", "GOOGL", "AMZN", "TSLA", "META", "AMD", # US Tech
    "005930.KS", "000660.KS", "373220.KS", "035420.KS", "035720.KS", # KR Major
    "Type Custom Ticker..." # Custom Option
]

selected_ticker = st.selectbox("Search Ticker", popular_tickers, index=0)

if selected_ticker == "Type Custom Ticker...":
    ticker = st.text_input("Enter Custom Ticker", "AAPL")
else:
    ticker = selected_ticker

analyze_btn = st.button("Analyze")

if analyze_btn:
    if not os.environ.get("GOOGLE_API_KEY"):
        st.error("Please set your Google API Key in the sidebar or .env file.")
        st.stop()
    if not os.environ.get("TAVILY_API_KEY"):
        st.error("Please set your Tavily API Key in the sidebar or .env file.")
        st.stop()

    INPUT_MESSAGE = f"Analyze the stock {ticker}. Provide a detailed investment report."
    
    st.write(f"Analyzing **{ticker}** with **{model_name}**...")
    
    # Placeholder for thinking process
    process_container = st.expander("Thinking Process", expanded=True)
    final_output_container = st.container()

    try:
        # Run the graph
        # Instantiate graph dynamically to pick up the latest API Key from env
        graph = get_graph(model_name=model_name)
        
        with process_container:
            history = []
            for event in graph.stream({"messages": [HumanMessage(content=INPUT_MESSAGE)]}):
                for value in event.values():
                    # value['messages'] is a list of messages. Last one is the new one.
                    if "messages" in value:
                        last_msg = value["messages"][-1]
                        if last_msg.type == "ai":
                            if last_msg.tool_calls:
                                st.write(f"🛠️ **Calling Tools:** {[tc['name'] for tc in last_msg.tool_calls]}")
                            else:
                                # This is likely the final response or an intermediate thought without tool call
                                pass
                        elif last_msg.type == "tool":
                            # Tool output
                            st.write(f"✅ **Tool Output Received**: {last_msg.name}")
                        
                        history.append(last_msg)

        # The final state should contain the complete history.
        # The final answer is the content of the last AI message.
        final_message = history[-1]
        
        # Helper to extract text from content (it can be str or list of dicts)
        final_content = final_message.content
        if isinstance(final_content, list):
            # Extract text from blocks
            text_blocks = [block.get("text", "") for block in final_content if block.get("type") == "text"]
            final_content = "\n".join(text_blocks)
        
        with final_output_container:
            st.markdown("## 📊 Investment Report")
            st.markdown(final_content)

    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
