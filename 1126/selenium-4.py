from selenium import webdriver
import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.tenlong.com.tw/")
#

search = driver.find_element(By.XPATH, '//*[@id="header-search-keyword"]')
search.send_keys("python")
time.sleep(2)
search.send_keys(Keys.ENTER)

time.sleep(10)


# btn = driver.find_element(By.XPATH,'/html/body/div[3]/div[3]/div/div[1]/div[3]/h2[1]/a[1]')
#
# btn.click()
#
# time.sleep(5)
#
# book = driver.find_element(By.XPATH, '/html/body/div[3]/div[3]/div/div/div/div[1]/div[2]/ul/li[1]/a/img')
#
# book.click()
#
# time.sleep(5)

driver.quit()