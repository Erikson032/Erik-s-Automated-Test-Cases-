from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print('🚀 Quick Account Creation Test')

driver = webdriver.Firefox()
try:
    driver.get('https://automationexercise.com/signup')
    time.sleep(2)

    # Quick signup
    driver.find_element(By.NAME, 'name').send_keys('Erik Test')
    driver.find_element(By.NAME, 'email').send_keys('erik0000ep@gmail.com')
    driver.find_element(
        By.XPATH, '//button[contains(text(), "Signup")]').click()
    time.sleep(3)

    # Check result
    if 'already exist' in driver.page_source.lower():
        print('✅ Account already exists (expected)')
    elif 'email' in driver.current_url.lower():
        print('✅ Reached account details page')
        # Fill minimal required fields and create account
        driver.find_element(By.ID, 'password').send_keys('erik12345!')
        driver.find_element(By.ID, 'first_name').send_keys('Erik')
        driver.find_element(By.ID, 'last_name').send_keys('Test')
        driver.find_element(By.ID, 'address1').send_keys('123 Test St')
        driver.find_element(By.ID, 'mobile_number').send_keys('1234567890')
        driver.find_element(
            By.XPATH, '//button[contains(text(), "Create Account")]').click()
        time.sleep(3)

        if 'created' in driver.page_source.lower():
            print('🎉 Account created successfully!')
        else:
            print('❌ Account creation failed')
    else:
        print('❌ Unexpected result')

finally:
    driver.quit()
