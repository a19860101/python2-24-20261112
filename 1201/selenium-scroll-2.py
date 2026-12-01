from selenium import webdriver
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import staleness_of

driver = webdriver.Chrome()
url = 'https://www.nike.com/tw/w/sale-3yaep'
driver.get(url)
driver.maximize_window()
time.sleep(2)

# driver.execute_script("window.scrollTo(0,document.body.scrollHeight - 1500)")
# driver.execute_script("window.scrollBy(0,4000)")
# time.sleep(5)
# driver.execute_script("window.scrollBy(0,4000)")
# time.sleep(5)
# driver.execute_script("window.scrollBy(0,4000)")
# time.sleep(5)
p_number = 0
while True:
    driver.execute_script("window.scrollBy(0,window.innerHeight )")
    time.sleep(1)
    driver.execute_script("window.scrollBy(0,window.innerHeight )")
    time.sleep(1)
    driver.execute_script("window.scrollBy(0,window.innerHeight )")
    time.sleep(1)
    driver.execute_script("window.scrollBy(0,window.innerHeight )")
    time.sleep(1)
    driver.execute_script("window.scrollBy(0,window.innerHeight )")
    time.sleep(1)
    # driver.execute_script("window.scrollBy(0,6000)")
    products = driver.find_elements(By.CLASS_NAME, 'product-card')
    if p_number == len(products):
        break
    p_number = len(products)


for product in products:
    title = product.find_element(By.CLASS_NAME, 'product-card__link-overlay').text
    print(title)

print(p_number)
driver.quit()