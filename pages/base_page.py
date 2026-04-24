import allure
from selenium.webdriver.common.by import By

from pages.base_actions import BaseActions
from pages.components.header_component import HeaderComponent
from pages.components.login_modal_component import LoginModalComponent


class BasePage(BaseActions):
    events_link_locator = (By.XPATH,
                           "//header//a[contains(@class, 'url-name') and (contains(., 'Події') or contains(., 'Events'))]")

    def __init__(self, driver):
        super().__init__(driver)

    @property
    def header(self):
        with allure.step("Accessing the Page Header"):
            header_node_locator = (By.CSS_SELECTOR, "app-header header")
            header_node = self.get_element(header_node_locator, "visibility")  # Драйвер шукає "кімнату" (хедер)
            return HeaderComponent(header_node)  # А компонент шукає шось вже всередині цієї кімнати

    @property  # Пошук елемента відбудеться тільки після звернення до модалки
    def login_modal(self):
        with allure.step("Accessing the Login Modal"):
            modal_node_locator = (By.TAG_NAME, "app-auth-modal")
            modal_node = self.get_element(modal_node_locator, "visibility")  # Драйвер шукає "кімнату" (модалка)
            return LoginModalComponent(modal_node)
