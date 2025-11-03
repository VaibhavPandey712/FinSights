import yfinance as yf

def get_stock_data(company):
    stock = yf.Ticker(company)
    hist = stock.history(period="5d")
    last = hist.iloc[-1]
    return {
        "symbol": company,
        "price": round(last["Close"], 2),
        "change": round(last["Close"] - last["Open"], 2)
    }
