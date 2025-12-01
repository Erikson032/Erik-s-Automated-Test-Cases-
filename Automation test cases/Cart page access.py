from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 TEST: Cart page access')

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    driver.get('https://automationexercise.com/view_cart')
    time.sleep(3)

    # Check cart page elements
    if 'shopping cart' in driver.page_source.lower() or 'cart' in driver.page_source.lower():
        print('✅ Cart page - LOADED SUCCESSFULLY')
        print(f'📄 Page title: {driver.title}')
    else:
        print('❌ Cart page - FAILED TO LOAD')

finally:
    driver.quit()
