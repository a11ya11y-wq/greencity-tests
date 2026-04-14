from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.components.event_card_component import EventCardComponent


class EventsPage(BasePage):
    list_view_locator = (By.XPATH, "//em[@class='fa fa-bars']")
    grid_view_locator = (By.XPATH, "//em[@class='fa fa-th-large']")
    create_event_btn_locator = (By.CSS_SELECTOR, ".secondary-global-button.m-btn")
    event_cards_locator = (By.XPATH, "//mat-card")
    event_container_locator = (By.CLASS_NAME, "event-list")

    def __init__(self, driver):
        super().__init__(driver)

    def get_list_view_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.list_view_locator))

    def switch_to_list_view(self):
        self.get_list_view_btn().click()

    def get_grid_view_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.grid_view_locator))

    def switch_to_grid_view(self):
        self.get_grid_view_btn().click()

    def get_create_event_btn(self):
        return self.wait.until(EC.element_to_be_clickable(self.create_event_btn_locator))

    def click_create_event_btn(self):
        self.get_create_event_btn().click()

    def get_event_container_class(self):
        return self.wait.until(EC.visibility_of_element_located(self.event_container_locator)).get_attribute("class")

    def get_all_events_cards(self) -> list[EventCardComponent]:
        card_nodes = self.wait.until(EC.visibility_of_all_elements_located(self.event_cards_locator))
        return [EventCardComponent(node) for node in card_nodes]
