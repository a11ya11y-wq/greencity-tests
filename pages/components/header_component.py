import allure
from selenium.webdriver.common.by import By

from pages.components.base_component import BaseComponent


class HeaderComponent(BaseComponent):
    sign_in_button_locator = (By.CSS_SELECTOR, ".header_navigation-menu-right-list > .header_sign-in-link")
    events_link_locator = (By.XPATH,
                           "//a[contains(@class, 'url-name') and contains(., 'Події') or contains(., 'Events')]")

    def __init__(self, root):
        super().__init__(root)  # виклик конструктора батьківського класу

    @allure.step("Getting 'Sign In' button from the header")
    def get_sign_in_btn(self):
        return self.get_element(self.sign_in_button_locator, "clickable")

    @allure.step("Clicking 'Sign In' button in the header")
    def click_sign_in(self):
        btn = self.get_sign_in_btn()
        btn.click()

    @allure.step("Getting 'Events' link from the header")
    def get_events_link(self):
        return self.get_element(self.events_link_locator, "clickable")

    @allure.step("Navigating to the 'Events' page through the header")
    def navigate_events_page(self):
        events_link = self.get_events_link()
        events_link.click()
