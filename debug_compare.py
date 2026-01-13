import yfinance as yf
import json

def test_ticker(symbol):
    print(f"\n--- Testing {symbol} ---")
    try:
        stock = yf.Ticker(symbol)
        
        print("1. fast_info:")
        try:
            print(f"Price: {stock.fast_info.last_price}")
            print(f"Cap: {stock.fast_info.market_cap}")
        except Exception as e:
            print(f"fast_info failed: {e}")

        print("2. info keys:")
        info = stock.info
        # Print only relevant keys to avoid huge output
        keys = ["symbol", "longName", "currency", "currentPrice", "marketCap", "exchange"]
        filtered = {k: info.get(k) for k in keys}
        print(json.dumps(filtered, indent=2))
        
    except Exception as e:
        print(f"Critical Error for {symbol}: {e}")

test_ticker("BABA")
test_ticker("BE")
