from selenium import webdriver
import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.google.com")
# 全螢幕
driver.maximize_window()

search = driver.find_element(By.CLASS_NAME, 'gLFyf')
time.sleep(2)
search.send_keys("p")
time.sleep(1.2)
search.send_keys("y")
time.sleep(0.6)
search.send_keys("t")
time.sleep(1)
search.send_keys("h")
time.sleep(0.3)
search.send_keys("o")
time.sleep(0.2)
search.send_keys("n")
time.sleep(0.1)
search.send_keys(Keys.ENTER)


time.sleep(5)

driver.quit()