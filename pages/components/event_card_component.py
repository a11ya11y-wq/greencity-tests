from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.components.base_component import BaseComponent


class EventCardComponent(BaseComponent):
    more_btn_locator = (By.XPATH, ".//div[@class='btn-group']/button[contains(@class, 'secondary-global-button')]")
    card_title_locator = (By.XPATH, ".//p[contains(@class, 'event-name')]")

    def __init__(self, root):
        super().__init__(root)

    def get_more_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.more_btn_locator))

    def click_more_btn(self):
        self.get_more_btn().click()

    def get_card_title(self):
        title = self.wait.until(EC.visibility_of_element_located(self.card_title_locator))
        return title.text
