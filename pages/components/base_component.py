from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait


class BaseComponent:

    def __init__(self, root: WebElement):
        self.node = root

        # Автоматично дістає посилання на драйвер з самого елемента
        self.driver = root.parent  # Те саме що ми передамо драйвер як аргумент

        self.wait = WebDriverWait(self.driver, 10)
