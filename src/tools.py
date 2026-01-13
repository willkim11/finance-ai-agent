import yfinance as yf
from langchain_core.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults

@tool
def get_stock_fundamentals(ticker: str) -> dict:
    """
    Get fundamental data for a given stock ticker (e.g., 'AAPL', 'KRW=X').
    Returns current price, market cap, PE ratio, etc.
    """
    try:
        stock = yf.Ticker(ticker)
        
        # 1. Try fast_info first for real-time data (more reliable)
        try:
            current_price = stock.fast_info.last_price
            market_cap = stock.fast_info.market_cap
        except:
            current_price = None
            market_cap = None

        # 2. Try regular info for metadata
        info = stock.info
        
        # Fallback if fast_info failed
        if current_price is None:
            current_price = info.get("currentPrice") or info.get("regularMarketPrice")
        if market_cap is None:
            market_cap = info.get("marketCap")
            
        fundamentals = {
            "symbol": info.get("symbol") or ticker,
            "longName": info.get("longName") or info.get("shortName"),
            "currency": info.get("currency"),
            "currentPrice": current_price,
            "marketCap": market_cap,
            "trailingPE": info.get("trailingPE"),
            "forwardPE": info.get("forwardPE"),
            "dividendYield": info.get("dividendYield"),
            "sector": info.get("sector"),
            "summary": info.get("longBusinessSummary"),
            "exchange": info.get("exchange"), # Added to check exchange
        }
        return fundamentals
    except Exception as e:
        return {"error": f"Failed to fetch data for {ticker}: {str(e)}"}

@tool
def get_stock_news(query: str) -> str:
    """
    Search for the latest news articles related to a stock query.
    Returns 3 most relevant results.
    """
    try:
        search = TavilySearchResults(max_results=3)
        results = search.invoke(query)
        # Simplify results
        formatted_results = []
        for r in results:
            formatted_results.append(f"Title: {r.get('content')}\nURL: {r.get('url')}\n")
        return "\n---\n".join(formatted_results)
    except Exception as e:
        return f"Error searching news: {str(e)}"
