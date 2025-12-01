from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 TEST: Navigation menu works')

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    driver.get('https://automationexercise.com')
    time.sleep(3)

    menu_items = [
        ('Products', '//a[@href="/products"]'),
        ('Contact Us', '//a[@href="/contact_us"]'),
        ('Test Cases', '//a[@href="/test_cases"]')
    ]

    for name, xpath in menu_items:
        try:
            driver.find_element(By.XPATH, xpath).click()
            time.sleep(2)
            print(f'✅ {name} - Navigation successful')
            driver.back()
            time.sleep(1)
        except Exception as e:
            print(f'❌ {name} - Navigation failed')

finally:
    driver.quit()
