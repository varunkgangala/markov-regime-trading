import yfinance as yf
import pandas as pd
def get_data(symbol="RELIANCE.NS",period="1y"):
    try:
        df=yf.download(symbol,period=period,progress=False,auto_adjust=True)
        if df is None or df.empty:
            return pd.DataFrame()
        df=df.reset_index()
        if "Close" not in df.columns:
            return pd.DataFrame()
        df["returns"]=df["Close"].pct_change()
        df=df.dropna()
        return df
    except Exception as e:
        print("Error:",e)
        return pd.DataFrame()