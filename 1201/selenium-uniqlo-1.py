from selenium import webdriver
import time
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


driver = webdriver.Chrome()
url = 'https://www.uniqlo.com/tw/zh_TW/c/feature-sale.html'
driver.get(url)
driver.maximize_window()
time.sleep(5)


product_number = 0
while True:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    # time.sleep(5)
    products = driver.find_elements(By.CLASS_NAME, 'product-li')
    # if product_number == len(products):
    #     break
    # product_number = len(products)
    # print(f'目前商品數量:{product_number}')
    try:
        WebDriverWait(driver, 10).until(
            EC.invisibility_of_element_located((By.CLASS_NAME, 'loading-paging'))
        )
    except Exception as e:
        print(e)
        print('error')
    if product_number == len(products):
        break
    product_number = len(products)
    print(f'目前商品數量:{product_number}')

# loading-paging
print(len(products))

driver.quit()