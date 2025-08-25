# import data 

import yfinance as yf

data=yf.download("AAPL",start="2018-01-01", end="2025-01-01")
data.head()