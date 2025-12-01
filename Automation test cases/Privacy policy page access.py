from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 TEST: Privacy policy page access')

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    driver.get('https://automationexercise.com')
    time.sleep(3)

    # Scroll to footer
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    # Find and click Privacy Policy link
    privacy_link = driver.find_element(
        By.XPATH, "//a[contains(text(), 'Privacy Policy') or contains(@href, 'privacy')]")
    privacy_link.click()
    time.sleep(3)

    # Verify privacy policy page loaded
    page_title = driver.title.lower()
    page_content = driver.page_source.lower()

    if 'privacy' in page_title or 'privacy' in page_content or 'policy' in page_content:
        print('✅ Privacy Policy page - LOADED SUCCESSFULLY')
        print(f'📄 Page title: {driver.title}')

        # Check for legal content
        if 'terms' in page_content or 'rights' in page_content or 'data' in page_content:
            print('✅ Legal content - FOUND')
        else:
            print('⚠️  Legal content - LIMITED')

    else:
        print('❌ Privacy Policy page - FAILED TO LOAD')

finally:
    driver.quit()
