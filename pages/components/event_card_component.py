import allure
from selenium.webdriver.common.by import By

from pages.components.base_component import BaseComponent


class EventCardComponent(BaseComponent):
    more_btn_locator = (By.XPATH, ".//div[@class='btn-group']/button[contains(@class, 'secondary-global-button')]")
    card_title_locator = (By.XPATH, ".//p[contains(@class, 'event-name')]")

    def __init__(self, root):
        super().__init__(root)

    @allure.step("Getting 'More' button for an event card")
    def get_more_btn(self):
        return self.get_element(self.more_btn_locator, "clickable")

    @allure.step("Clicking 'More' button to open event details")
    def click_more_btn(self):
        self.get_more_btn().click()

    @allure.step("Extracting title text from the event card")
    def get_card_title(self):
        title = self.get_element(self.card_title_locator, "visibility")
        return title.text
