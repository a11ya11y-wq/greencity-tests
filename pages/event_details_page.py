import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class EventDetailsPage(BasePage):
    event_title_locator = (By.XPATH, "//div[@class='event-title']")

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Getting the event page title")
    def get_event_page_title(self):
        return self.get_element(self.event_title_locator, "visibility")
