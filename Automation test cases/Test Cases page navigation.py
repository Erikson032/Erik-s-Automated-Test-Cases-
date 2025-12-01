from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 TEST: Test Cases page navigation')

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    driver.get('https://automationexercise.com')
    time.sleep(3)

    # Navigate to Test Cases page
    test_cases_link = driver.find_element(By.XPATH, "//a[@href='/test_cases']")
    test_cases_link.click()
    time.sleep(3)

    # Verify we're on the right page
    if 'test cases' in driver.page_source.lower():
        print('✅ Test Cases page - LOADED SUCCESSFULLY')
        print(f'📄 Page title: {driver.title}')
    else:
        print('❌ Test Cases page - FAILED TO LOAD')

finally:
    driver.quit()
