from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class EventDetailsPage(BasePage):
    event_title_locator = (By.XPATH, "//div[@class='event-title']")

    def __init__(self, driver):
        super().__init__(driver)

    def get_event_page_title(self):
        return self.wait.until(EC.visibility_of_element_located(self.event_title_locator))
