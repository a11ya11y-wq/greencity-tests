import pytest
from selenium import webdriver

from config import Config
from pages.events_page import EventsPage


@pytest.fixture(scope="function")
def init_driver():
    options = webdriver.ChromeOptions()

    if Config.HEADLESS_MODE:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1920, 1080)

    driver.get(Config.BASE_UI_URL)

    yield driver

    driver.quit()


@pytest.fixture(scope="function")
def login_user(init_driver):
    events_page = EventsPage(init_driver)

    events_page.header.click_sign_in()
    events_page.login_modal.fill_login_form(Config.USER_EMAIL, Config.USER_PASSWORD)
    events_page.login_modal.click_sbt_btn()
    events_page.login_modal.wait_until_closed()

    events_page.header.navigate_events_page()
