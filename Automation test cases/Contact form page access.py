from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 TEST: Contact form page access')

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    driver.get('https://automationexercise.com/contact_us')
    time.sleep(3)

    # Check contact form elements
    elements_to_check = [
        ('Name Field', "//input[@name='name']"),
        ('Email Field', "//input[@name='email']"),
        ('Message Field', "//textarea[@name='message']"),
        ('Submit Button', "//input[@name='submit']")
    ]

    all_loaded = True
    for name, xpath in elements_to_check:
        try:
            driver.find_element(By.XPATH, xpath)
            print(f'✅ {name} - FOUND')
        except:
            print(f'❌ {name} - MISSING')
            all_loaded = False

    print(f'🎯 RESULT: {"PASS" if all_loaded else "FAIL"}')

finally:
    driver.quit()
