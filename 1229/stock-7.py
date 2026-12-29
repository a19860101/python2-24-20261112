import mplfinance as mpl
import yfinance as yf
import matplotlib.pyplot as plt

plt.rc('font',family='Microsoft YaHei')
code = '0050.TW'

stock = yf.Ticker(code)
result = stock.history(start='2026-12-01', end='2026-12-29', auto_adjust=True)

market_color = mpl.make_marketcolors(
    up='red',
    down='green',
    inherit=True,
)

style = mpl.make_mpf_style(
    marketcolors=market_color,
)

mpl.plot(result, type='candle', style=style, volume=True, mav=5, figsize=(10,5))
