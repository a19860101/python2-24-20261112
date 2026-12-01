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

p_number = 0
no_change = 0
while True:
    driver.execute_script("window.scrollBy(0, window.innerHeight * 0.8);")
    time.sleep(1)
    products = driver.find_elements(By.CLASS_NAME, 'product-card')
    current_count = len(products)

    at_bottom = driver.execute_script("""
        const page = document.scrollingElement;
        return page.scrollTop + page.clientHeight >= page.scrollHeight - 10
    """)

    if current_count > p_number:
        no_change = 0
        print(f'目前商品數量:{current_count}')
    elif at_bottom:
        no_change += 1

        if no_change >= 5:
            break

        time.sleep(3)
        driver.execute_script("window.scrollTo(0, -window.innerHeight * 0.5);")
    else:
        no_change = 0
    p_number = current_count
# for product in products:
#     title = product.find_element(By.CLASS_NAME, 'product-card__link-overlay').text
#     print(title)
#
# print(p_number)
driver.quit()