import yfinance as yf
import matplotlib.pyplot as plt

code = '2330.TW'

stock = yf.Ticker(code)
# result = stock.history(period='1mo', interval='1d')
result = stock.history(period='1d', interval='5m')
# result = stock.history(period='1d', interval='1h')
print(result['Close'])

plt.figure(figsize=(16,9))
plt.plot(result.index,result['Close'],color='red')
plt.plot(result.index,result['Open'], color='blue')
plt.show()