from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 TEST: Search for existing product')

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    driver.get('https://automationexercise.com/products')
    time.sleep(3)

    # Perform search
    search_box = driver.find_element(By.ID, 'search_product')
    search_box.send_keys('Blue Top')
    driver.find_element(By.ID, 'submit_search').click()
    time.sleep(3)

    # Check results
    if 'Blue Top' in driver.page_source:
        print('✅ Search test - PASSED (Product found)')
    else:
        print('❌ Search test - FAILED (Product not found)')

finally:
    driver.quit()
