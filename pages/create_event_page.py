from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CreateEventPage(BasePage):
    page_title_locator = (By.XPATH, "//h3[@class='ng-star-inserted']")
    title_field_locator = (By.XPATH, "//input[@formcontrolname='title']")
    publish_btn_locator = (By.XPATH, "//button[@class='primary-global-button submit-buttons']")

    def __init__(self, driver):
        super().__init__(driver)

    def get_page_title(self):
        page_title = self.wait.until(EC.visibility_of_element_located(self.page_title_locator))
        return page_title.text

    def fill_title_field(self, title):
        title_field = self.wait.until(EC.visibility_of_element_located(self.title_field_locator))
        title_field.send_keys(title)

    def is_publish_button_enabled(self):
        return self.wait.until(EC.visibility_of_element_located(self.publish_btn_locator)).is_enabled()
