from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 TEST: Footer section verification')

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    driver.get('https://automationexercise.com')
    time.sleep(3)

    # Scroll to footer
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    # Check footer elements
    elements_to_check = [
        ('Footer Section', "//footer[@id='footer']"),
        ('Newsletter', "//div[contains(@class, 'single-widget')]//h2"),
        ('Social Media Icons', "//div[@class='social-icons']//a")
    ]

    all_loaded = True
    for name, xpath in elements_to_check:
        try:
            elements = driver.find_elements(By.XPATH, xpath)
            if elements:
                print(f'✅ {name} - FOUND ({len(elements)} items)')
            else:
                print(f'❌ {name} - MISSING')
                all_loaded = False
        except:
            print(f'❌ {name} - ERROR')
            all_loaded = False

    print(f'🎯 RESULT: {"PASS" if all_loaded else "FAIL"}')

finally:
    driver.quit()
