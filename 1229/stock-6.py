import yfinance as yf
import matplotlib.pyplot as plt

plt.rc('font',family='Microsoft YaHei')
code = '0050.TW'

stock = yf.Ticker(code)
result = stock.history(start='2026-12-01', end='2026-12-29', auto_adjust=True)

plt.rc('font',family='Microsoft YaHei')
fig, ax = plt.subplots(2,1,figsize=(12,9))
ax[0].plot(result.index, result['Open'], label='開盤價')
ax[0].plot(result.index, result['Close'], label='收盤價')
ax[0].legend()
ax[0].set_title('0050 12月走勢圖')
ax[0].grid(True, alpha=0.3)


ax[1].bar(result.index, result['Volume'], label='交易量')
ax[1].legend()
ax[1].set_title('0050 12月成交量')
ax[1].grid(True, alpha=0.3)

plt.legend()
plt.show()