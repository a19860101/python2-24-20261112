import yfinance as yf
import matplotlib.pyplot as plt
plt.rc('font',family='Microsoft YaHei')
code = '0050.TW'

stock = yf.Ticker(code)
result = stock.history(period='10d')

print(result.columns)
plt.figure(figsize=(10,5))
plt.bar(result.index, result['Volume'])
plt.show()