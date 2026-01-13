import yfinance as yf
try:
    print("Fetching BE...")
    be = yf.Ticker("BE")
    print(be.fast_info.last_price)
    print("Success")
except Exception as e:
    print(f"Error: {e}")
