from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 TEST: Login with valid credentials')
print('=' * 50)

# Test credentials
EMAIL = "erik0000ep@gmail.com"
PASSWORD = "erik12345!"

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    # Step 1: Go to Login page
    print('\n📄 Step 1: Navigating to Login page...')
    driver.get('https://automationexercise.com/login')
    time.sleep(3)

    # Verify login page loaded
    if 'login' in driver.current_url.lower():
        print('✅ Login page - LOADED SUCCESSFULLY')
    else:
        print('❌ Login page - FAILED TO LOAD')

    # Step 2: Enter email
    print('\n📧 Step 2: Entering email address...')
    email_field = driver.find_element(
        By.XPATH, "//input[@name='email' and @data-qa='login-email']")
    email_field.clear()
    email_field.send_keys(EMAIL)
    print(f'✅ Email entered: {EMAIL}')

    # Step 3: Enter password
    print('\n🔐 Step 3: Entering password...')
    password_field = driver.find_element(
        By.XPATH, "//input[@name='password' and @data-qa='login-password']")
    password_field.clear()
    password_field.send_keys(PASSWORD)
    print('✅ Password entered')

    # Step 4: Click login button
    print('\n🖱️ Step 4: Clicking login button...')
    login_button = driver.find_element(
        By.XPATH, "//button[contains(text(), 'Login') and @data-qa='login-button']")
    login_button.click()
    time.sleep(3)

    # Step 5: Verify login success
    print('\n✅ Step 5: Verifying login success...')

    # Check for successful login indicators
    success_indicators = [
        'Logged in as' in driver.page_source,
        'Logout' in driver.page_source,
        'Delete Account' in driver.page_source,
        'account' in driver.current_url.lower()
    ]

    if any(success_indicators):
        print('🎉 LOGIN SUCCESSFUL!')
        print('✅ User successfully logged in')
        print(f'📄 Current page: {driver.current_url}')

        # Check for welcome message
        if 'Logged in as' in driver.page_source:
            print('✅ "Logged in as" message displayed')

        # Check for logout option
        if 'Logout' in driver.page_source:
            print('✅ Logout option available')

    else:
        print('❌ LOGIN FAILED!')

        # Check for error messages
        error_indicators = [
            'incorrect' in driver.page_source.lower(),
            'error' in driver.page_source.lower(),
            'invalid' in driver.page_source.lower()
        ]

        if any(error_indicators):
            print('❌ Error message displayed')
        else:
            print('❌ No clear error message, but login failed')

    print('\n' + '=' * 50)
    print('📊 TEST SUMMARY:')
    print(f'📧 Email used: {EMAIL}')
    print(f'🔐 Password used: {PASSWORD}')
    print(f'🎯 Result: {"PASS" if any(success_indicators) else "FAIL"}')

finally:
    driver.quit()
    print('🔚 Firefox browser closed.')
