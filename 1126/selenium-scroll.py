from selenium import webdriver
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import staleness_of

driver = webdriver.Chrome()
url = 'https://www.nike.com/tw/'
driver.get(url)
driver.maximize_window()
time.sleep(2)

# 相對
# driver.execute_script("window.scrollBy(0,1000)")
# time.sleep(2)
# driver.execute_script("window.scrollBy(0,1000)")
# time.sleep(2)
# driver.execute_script("window.scrollBy(0,1000)")
# time.sleep(2)
# 絕對
# driver.execute_script('window.scrollTo(0,1000)')
# time.sleep(2)
# driver.execute_script('window.scrollTo(0,1000)')
# time.sleep(2)
# driver.execute_script('window.scrollTo(0,1000)')
# time.sleep(2)


driver.quit()