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

mens = driver.find_element(By.LINK_TEXT, '男款')
mens.click()
time.sleep(2)

shoes = driver.find_element(By.LINK_TEXT, '鞋款')
shoes.click()
time.sleep(2)

products = driver.find_elements(By.CLASS_NAME, 'product-card')
for product in products:
    title = product.find_element(By.CLASS_NAME, 'product-card__link-overlay').text
    sale = product.find_element(By.CLASS_NAME, 'is--current-price').text
    # price = product.find_element(By.CSS_SELECTOR, '.product-price.is--striked-out').text
    print(f'{title}')
    # print(f'原價:{price}')
    print(f'特價:{sale}')
    print('-' * 30)

driver.quit()
