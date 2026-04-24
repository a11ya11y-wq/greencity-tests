import allure
from selenium.webdriver.common.by import By

from pages.components.base_component import BaseComponent


class LoginModalComponent(BaseComponent):
    email_field_locator = (By.ID, "email")
    password_field_locator = (By.ID, "password")
    sbt_btn_locator = (By.XPATH, "//button[@type='submit']")
    modal_locator = (By.TAG_NAME, "app-auth-modal")

    def __init__(self, root):
        super().__init__(root)

    @allure.step("Filling login form with email: {email} and password: {password}")
    def fill_login_form(self, email, password):
        with allure.step("Filling email field"):
            email_input = self.get_element(self.email_field_locator, "visibility")
            email_input.clear()
            email_input.send_keys(email)

        with allure.step("Filling password field"):
            password_input = self.get_element(self.password_field_locator, "visibility")
            password_input.clear()
            password_input.send_keys(password)

    @allure.step("Getting 'Submit' button from the login modal")
    def get_sbt_btn(self):
        return self.get_element(self.sbt_btn_locator, "clickable")

    @allure.step("Clicking 'Submit' button to attempt login")
    def click_sbt_btn(self):
        self.get_sbt_btn().click()

    @allure.step("Checking if 'Submit' button is enabled")
    def is_sbt_btn_enabled(self):
        return self.get_element(self.sbt_btn_locator, "visibility").is_enabled()

    @allure.step("Waiting for the login modal to close")
    def wait_until_closed(self):
        return self.get_element(self.modal_locator, "invisibility")
