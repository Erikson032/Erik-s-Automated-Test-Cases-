from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 TEST: Delete User Account')
print('=' * 50)

# Test credentials
EMAIL = "erik0000ep@gmail.com"
PASSWORD = "erik12345!"

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    # Step 1: Login first
    print('\n🔐 Step 1: Logging into account...')
    driver.get('https://automationexercise.com/login')
    time.sleep(3)

    # Enter login credentials
    driver.find_element(By.NAME, 'email').send_keys(EMAIL)
    driver.find_element(By.NAME, 'password').send_keys(PASSWORD)
    driver.find_element(
        By.XPATH, '//button[contains(text(), "Login")]').click()
    time.sleep(3)

    # Verify login successful
    if 'Logged in as' not in driver.page_source:
        print('❌ LOGIN FAILED - Cannot proceed with account deletion')
        exit()

    print('✅ Login successful - proceeding to account deletion')

    # Step 2: Navigate to account deletion
    print('\n🗑️ Step 2: Navigating to delete account...')

    # Method 1: Try clicking "Delete Account" directly if visible
    try:
        delete_button = driver.find_element(
            By.XPATH, "//a[contains(text(), 'Delete Account') or contains(@href, 'delete')]")
        delete_button.click()
        print('✅ Delete account link clicked directly')
    except:
        # Method 2: Go to account settings first
        try:
            account_link = driver.find_element(
                By.XPATH, "//a[contains(text(), 'Account') or contains(@href, 'account')]")
            account_link.click()
            time.sleep(2)
            print('✅ Navigated to account settings')

            # Now look for delete option
            delete_button = driver.find_element(
                By.XPATH, "//a[contains(text(), 'Delete Account') or contains(@href, 'delete')]")
            delete_button.click()
            print('✅ Delete account link clicked from account page')
        except:
            # Method 3: Try common delete account locations
            driver.get('https://automationexercise.com/delete_account')
            print('✅ Direct navigation to delete account page')

    time.sleep(3)

    # Step 3: Confirm account deletion
    print('\n⚠️ Step 3: Confirming account deletion...')

    # Look for confirmation elements
    confirmation_indicators = [
        "//button[contains(text(), 'Delete')]",
        "//input[@value='Delete']",
        "//a[contains(text(), 'Confirm')]",
        "//button[contains(@class, 'delete')]"
    ]

    confirmation_clicked = False
    for xpath in confirmation_indicators:
        try:
            confirm_btn = driver.find_element(By.XPATH, xpath)
            confirm_btn.click()
            confirmation_clicked = True
            print('✅ Confirmation button clicked')
            break
        except:
            continue

    if not confirmation_clicked:
        print('⚠️ No confirmation button found, checking if deletion was automatic')

    time.sleep(3)

    # Step 4: Verify account deletion
    print('\n✅ Step 4: Verifying account deletion...')

    deletion_success_indicators = [
        'account deleted' in driver.page_source.lower(),
        'deleted successfully' in driver.page_source.lower(),
        'login' in driver.current_url.lower(),
        'signup' in driver.current_url.lower()
    ]

    if any(deletion_success_indicators):
        print('🎉 ACCOUNT DELETION SUCCESSFUL!')
        print('✅ User account has been deleted')
        print(f'📄 Current page: {driver.current_url}')

        # Try to login again to confirm deletion
        print('\n🔍 Step 5: Verifying account no longer exists...')
        driver.get('https://automationexercise.com/login')
        time.sleep(2)

        driver.find_element(By.NAME, 'email').send_keys(EMAIL)
        driver.find_element(By.NAME, 'password').send_keys(PASSWORD)
        driver.find_element(
            By.XPATH, '//button[contains(text(), "Login")]').click()
        time.sleep(3)

        if 'incorrect' in driver.page_source.lower() or 'invalid' in driver.page_source.lower():
            print('✅ CONFIRMED: Account no longer exists - login fails')
        else:
            print('⚠️ Account might still exist - login succeeded')

    else:
        print('❌ ACCOUNT DELETION MAY HAVE FAILED')
        print('⚠️ No clear deletion confirmation message')
        print(f'📄 Current page: {driver.current_url}')

    print('\n' + '=' * 50)
    print('📊 TEST SUMMARY:')
    print(f'📧 Account: {EMAIL}')
    print(
        f'🎯 Deletion Result: {"SUCCESS" if any(deletion_success_indicators) else "UNCERTAIN"}')

finally:
    driver.quit()
    print('🔚 Firefox browser closed.')
