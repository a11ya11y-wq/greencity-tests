from selenium.webdriver.common.by import By

from pages.components.base_component import BaseComponent


class HeaderComponent(BaseComponent):
    sign_in_button_locator = (By.CSS_SELECTOR, ".header_navigation-menu-right-list > .header_sign-in-link")
    events_link_locator = (By.XPATH,
                           "//a[contains(@class, 'url-name') and contains(., 'Події') or contains(., 'Events')]")

    def __init__(self, root):
        super().__init__(root)  # виклик конструктора батьківського класу

    def get_sign_in_btn(self):
        return self.get_element(self.sign_in_button_locator, "clickable")

    def click_sign_in(self):
        btn = self.get_sign_in_btn()
        btn.click()

    def get_events_link(self):
        return self.get_element(self.events_link_locator, "clickable")

    def navigate_events_page(self):
        events_link = self.get_events_link()
        events_link.click()
