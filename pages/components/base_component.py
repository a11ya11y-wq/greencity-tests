from selenium.webdriver.remote.webelement import WebElement

from pages.base_actions import BaseActions


class BaseComponent(BaseActions):

    def __init__(self, root: WebElement):
        self.node = root

        super().__init__(root.parent)
