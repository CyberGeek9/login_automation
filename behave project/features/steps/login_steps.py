from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
import time

@given(u'i am on the login page')
def step_impl(context):
    chrome_options = Options()
    chrome_options.add_argument("--ignore-certificate-errors")
    chrome_options.add_argument("--allow-insecure-localhost")
    chrome_options.add_argument("--ignore-ssl-errors=yes")
    chrome_options.add_argument("--start-maximized")

    context.driver = webdriver.Chrome(options=chrome_options)
    context.driver.get("https://ap58.qa.invisily.link:9898/web/login;sessionExpired=true")
    context.login_page = LoginPage(context.driver)

    # Verify we're on login page by checking username field is present
    context.login_page.enter_username("")  # This will wait for the field

@when(u'i entered the valid username and password')
def step_impl(context):
    print("\nAttempting to enter credentials...")
    context.login_page.enter_username("bk1177869@gmail.com")
    print("Username entered")
    context.login_page.enter_password("Ebryx@132724")
    print("Password entered")

@when(u'click on the submit button')
def step_impl(context):
    print("\nClicking login button...")
    context.login_page.click_login()
    print("Login button clicked")
    # Take screenshot after login attempt
    context.driver.save_screenshot("post_login.png")


@then(u'i should be redirected to the dashboard')
def step_impl(context):
    try:
        # Verify dashboard redirection
        WebDriverWait(context.driver, 25).until(
            lambda driver: "dashboard" in driver.current_url.lower()
        )
        print("\n[SUCCESS] Reached dashboard page")

        # Keep dashboard open for 5 seconds (adjust as needed)
        print("Keeping dashboard open for 25 seconds...")
        time.sleep(25)

    except Exception as e:
        print(f"\n[ERROR] Dashboard verification failed: {str(e)}")
        context.driver.save_screenshot("dashboard_error.png")
        raise
    finally:
        context.driver.quit()

