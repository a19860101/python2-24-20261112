import yfinance as yf
import matplotlib.pyplot as plt
plt.rc('font',family='Microsoft YaHei')
code = '0050.TW'

stock = yf.Ticker(code)
result = stock.history(period='6mo')
MA5 = result['Close'].rolling(5).mean()
MA20 = result['Close'].rolling(20).mean()
close = result['Close']
plt.figure(figsize=(16,9))
plt.plot(result.index, close, label='收盤價')
plt.plot(result.index, MA5, label='5日均線')
plt.plot(result.index, MA20, label='20日均線')

plt.legend()
plt.show()

