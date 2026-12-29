import yfinance as yf
import matplotlib.pyplot as plt

code = '2330.TW'
# result = yf.download(code, period='1mo')
# print(result)

stock = yf.Ticker(code)
result = stock.history(period='10d')
# d 天
# mo 月
# y 年

# print(result.columns)


# plt.figure(figsize=(10,5))
# plt.plot(result.index, result['Close'])

# plt.show()