from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time

print('🚀 STARTING FIREFOX AUTOMATION TEST')
print('=' * 50)

# Setup Firefox driver
service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

try:
    # Test 1: Home page loads completely
    print('\n📄 TEST 1: Home Page Loads Completely')
    driver.get('https://automationexercise.com')
    time.sleep(3)

    elements_to_check = [
        ('Logo', "//img[@alt='Website for automation practice']"),
        ('Navigation Menu', "//ul[@class='nav navbar-nav']"),
        ('Products Section', "//div[contains(@class, 'features_items')]"),
        ('Footer', "//footer[@id='footer']")
    ]

    all_loaded = True
    for name, xpath in elements_to_check:
        try:
            element = driver.find_element(By.XPATH, xpath)
            print(f'   ✅ {name} - LOADED')
        except:
            print(f'   ❌ {name} - MISSING')
            all_loaded = False

    print(f'   🎯 RESULT: {"PASS" if all_loaded else "FAIL"}')

    # Test 2: Navigation menu works
    print('\n🧭 TEST 2: Navigation Menu Works')
    menu_items = [
        ('Products', '//a[@href="/products"]'),
        ('Contact Us', '//a[@href="/contact_us"]')
    ]

    for name, xpath in menu_items:
        try:
            driver.find_element(By.XPATH, xpath).click()
            time.sleep(2)
            print(f'   ✅ {name} - Navigation successful')
            driver.back()
            time.sleep(1)
        except Exception as e:
            print(f'   ❌ {name} - Navigation failed: {e}')

    # Test 3: Search for product
    print('\n🔍 TEST 3: Search Functionality')
    try:
        driver.get('https://automationexercise.com/products')
        time.sleep(2)
        search_box = driver.find_element(By.ID, 'search_product')
        search_box.send_keys('Blue Top')
        driver.find_element(By.ID, 'submit_search').click()
        time.sleep(3)

        if 'Blue Top' in driver.page_source:
            print('   ✅ Search test - PASSED')
        else:
            print('   ❌ Search test - FAILED')
    except Exception as e:
        print(f'   ❌ Search test - ERROR: {e}')

    # Test 4: Login test
    print('\n🔐 TEST 4: Login Page Access')
    try:
        driver.get('https://automationexercise.com/login')
        time.sleep(2)

        # Check login form elements
        email_field = driver.find_element(By.NAME, 'email')
        password_field = driver.find_element(By.NAME, 'password')
        login_button = driver.find_element(
            By.XPATH, '//button[contains(text(), "Login")]')

        if email_field and password_field and login_button:
            print('   ✅ Login form - ALL ELEMENTS FOUND')
        else:
            print('   ❌ Login form - MISSING ELEMENTS')

    except Exception as e:
        print(f'   ❌ Login test - ERROR: {e}')

    print('\n' + '=' * 50)
    print('🎉 FIREFOX AUTOMATION TEST COMPLETED!')
    print('📊 Check above for individual test results')

finally:
    driver.quit()
    print('🔚 Firefox browser closed.')
