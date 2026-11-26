from selenium import webdriver
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
url = 'https://www.nike.com/tw/w/sale-3yaep'
driver.get(url)
driver.maximize_window()

products = driver.find_elements(By.CLASS_NAME, 'product-card')

print(len(products))

for product in products:
    title = product.find_element(By.CLASS_NAME, 'product-card__link-overlay').text
    sale = product.find_element(By.CLASS_NAME, 'is--current-price').text
    price = product.find_element(By.CSS_SELECTOR, '.product-price.is--striked-out').text
    print(f'{title}')
    print(f'原價:{price}')
    print(f'特價:{sale}')
    print('-'*30)
time.sleep(3)
driver.quit()

