import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from src.tools import get_stock_fundamentals, get_stock_news

# Define the tools
# Define the tools
tools = [get_stock_fundamentals, get_stock_news]

def get_runnable(model_name="gemini-1.5-flash"):
    # Initialize LLM
    # The key must be set in os.environ["GOOGLE_API_KEY"] BEFORE calling this function
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        api_key = "dummy_key_to_pass_validation"
        
    llm = ChatGoogleGenerativeAI(model=model_name, temperature=0, google_api_key=api_key)

    # Bind tools to the LLM
    llm_with_tools = llm.bind_tools(tools)
    
    # System Prompt (kept same)
    system_prompt = """You are a Senior Quantitative Analyst working for a top-tier investment firm.
Your goal is to produce a comprehensive investment report based on data.

When a user asks for an analysis of a stock:
1. Use `get_stock_fundamentals` to gather key financial data.
2. Use `get_stock_news` to find the latest relevant news.
3. Synthesize all information into a FINAL REPORT.

**Constraint**: The final report MUST be written in **Korean** and formatted in **Markdown**.

The report structure should be:
# [Stock Name (Ticker)] Investment Report

## 1. Market Status (현재 시장 현황)
- Price, Market Cap, PE Ratio, etc.

## 2. Key News (주요 뉴스 요약)
- Summary of recent news.

## 3. Risk Factors (리스크 요인)
- Potential risks based on data and news.

## 4. Final Opinion (최종 투자의견)
- Buy/Sell/Hold recommendation with justification.

Always be professional, objective, and data-driven.
"""
    # Create the prompt template
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="messages"),
    ])

    return prompt | llm_with_tools
