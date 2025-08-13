# # pages/login_page.py
# from selenium.webdriver.common.by import By
#
# from selenium.webdriver.common.by import By
#
# class LoginPage:
#     def __init__(self, driver):
#         self.driver = driver
#         self.username_input = (By.ID, "username")     # Update with actual ID
#         self.password_input = (By.ID, "password")
#         self.login_button = (By.ID, "submit")
#
#     def enter_username(self, username):
#         self.driver.find_element(*self.username_input).send_keys(username)
#
#     def enter_password(self, password):
#         self.driver.find_element(*self.password_input).send_keys(password)
#
#     def click_login(self):
#         self.driver.find_element(*self.login_button).click()
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

        # Define locators
        self.username_field = (By.ID, "username")  # Adjust to match your actual page
        self.password_field = (By.ID, "password")  # Adjust to match your actual page
        self.login_button = (By.XPATH, "//button[@type='submit']")  # Adjust to match your actual page

    def enter_username(self, username):
        element = self.wait.until(EC.element_to_be_clickable(self.username_field))
        element.clear()
        element.send_keys(username)

    def enter_password(self, password):
        element = self.wait.until(EC.element_to_be_clickable(self.password_field))
        element.clear()
        element.send_keys(password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.login_button)).click()