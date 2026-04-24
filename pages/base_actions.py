from typing import Literal, Union

import allure
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import Config

WaitCondition = Literal["visibility", "all_visibility", "invisibility", "clickable"]
WaitResult = Union[WebElement, list[WebElement], bool]


class BaseActions:
    def __init__(self, driver):
        self.driver = driver

    def wait(self, timeout=None):
        if timeout is None:
            timeout = Config.EXPLICIT_WAIT_TIMEOUT
        return WebDriverWait(self.driver, timeout)

    @allure.step("Getting element {locator} with condition: {condition}")
    def get_element(self, locator, condition: WaitCondition = "visibility", timeout=None) -> WaitResult:
        conditions = {
            "visibility": EC.visibility_of_element_located,
            "clickable": EC.element_to_be_clickable,
            "all_visibility": EC.visibility_of_all_elements_located,
            "invisibility": EC.invisibility_of_element_located
        }
        return self.wait(timeout).until(conditions[condition](locator))
