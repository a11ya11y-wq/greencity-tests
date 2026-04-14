from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.components.header_component import HeaderComponent
from pages.components.login_modal_component import LoginModalComponent


class BasePage:
    events_link_locator = (By.XPATH,
                           "//header//a[contains(@class, 'url-name') and contains(., 'Події') or contains(., 'Events')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @property
    def header(self):
        header_node_locator = (By.CSS_SELECTOR, "app-header header")
        header_node = self.wait.until(
            EC.visibility_of_element_located(header_node_locator))  # Драйвер шукає "кімнату" (хедер)
        return HeaderComponent(header_node)  # А компонент шукає шось вже всередині цієї кімнати

    @property  # Пошук елемента відбудеться тільки після звернення до модалки
    def login_modal(self):
        modal_node_locator = (By.TAG_NAME, "app-auth-modal")
        modal_node = self.wait.until(EC.visibility_of_element_located(modal_node_locator))
        return LoginModalComponent(modal_node)
