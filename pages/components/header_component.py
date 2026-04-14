from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.components.base_component import BaseComponent


class HeaderComponent(BaseComponent):
    sign_in_button_locator = (By.CSS_SELECTOR, ".header_navigation-menu-right-list > .header_sign-in-link")
    events_link_locator = (By.XPATH,
                           "//a[contains(@class, 'url-name') and contains(., 'Події') or contains(., 'Events')]")

    def __init__(self, root):
        super().__init__(root)  # виклик конструктора батьківського класу

    def get_sign_in_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.sign_in_button_locator))

    def click_sign_in(self):
        btn = self.get_sign_in_btn()
        btn.click()

    def get_events_link(self):
        return self.wait.until(EC.element_to_be_clickable(self.events_link_locator))

    def navigate_events_page(self):
        events_link = self.get_events_link()
        events_link.click()
