from selenium import webdriver
import time
driver = webdriver.Chrome()

driver.get("https://www.google.com")

# 全螢幕
driver.maximize_window()

# 截圖
driver.save_screenshot("screenshot2.png")

time.sleep(5)

driver.quit()