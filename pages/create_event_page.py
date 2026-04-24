import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CreateEventPage(BasePage):
    page_title_locator = (By.XPATH, "//h3[@class='ng-star-inserted']")
    title_field_locator = (By.XPATH, "//input[@formcontrolname='title']")
    publish_btn_locator = (By.XPATH, "//button[@class='primary-global-button submit-buttons']")

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Getting the page title")
    def get_page_title(self):
        page_title = self.get_element(self.page_title_locator, "visibility")
        return page_title.text

    @allure.step("Filling the title field with: {title}")
    def fill_title_field(self, title):
        title_field = self.get_element(self.title_field_locator, "visibility")
        title_field.send_keys(title)

    @allure.step("Checking if the Publish button is enabled")
    def is_publish_button_enabled(self):
        return self.get_element(self.publish_btn_locator, "visibility").is_enabled()
