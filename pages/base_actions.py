from typing import Literal, Union

from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BaseActions:
    def __init__(self, driver):
        self.driver = driver

    def wait(self, timeout=10):
        return WebDriverWait(self.driver, timeout)

    WaitCondition = Literal["visibility", "all_visibility", "invisibility", "clickable"]
    WaitResult = Union[WebElement, list[WebElement], bool]

    def get_element(self, locator, condition: WaitCondition = "visibility", timeout=10) -> WaitResult:
        conditions = {
            "visibility": EC.visibility_of_element_located,
            "clickable": EC.element_to_be_clickable,
            "all_visibility": EC.visibility_of_all_elements_located,
            "invisibility": EC.invisibility_of_element_located
        }
        return self.wait(timeout).until(conditions[condition](locator))
