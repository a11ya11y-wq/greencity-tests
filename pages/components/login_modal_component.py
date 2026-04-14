from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.components.base_component import BaseComponent


class LoginModalComponent(BaseComponent):
    email_field_locator = (By.ID, "email")
    password_field_locator = (By.ID, "password")
    sbt_btn_locator = (By.XPATH, "//button[@type='submit']")

    def __init__(self, root):
        super().__init__(root)

    def fill_login_form(self, email, password):
        email_input = self.wait.until(EC.visibility_of_element_located(self.email_field_locator))
        email_input.clear()
        email_input.send_keys(email)

        password_input = self.wait.until(EC.visibility_of_element_located(self.password_field_locator))
        password_input.clear()
        password_input.send_keys(password)

    def get_sbt_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.sbt_btn_locator))

    def click_sbt_btn(self):
        self.get_sbt_btn().click()

    def is_sbt_btn_enabled(self):
        return self.wait.until(EC.visibility_of_element_located(self.sbt_btn_locator)).is_enabled()
