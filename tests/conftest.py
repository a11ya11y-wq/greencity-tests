import allure
import pytest
from selenium import webdriver

from config import Config
from pages.events_page import EventsPage


@pytest.fixture(scope="function")
def init_driver():
    with allure.step("Initialize WebDriver and open the application"):
        options = webdriver.ChromeOptions()

        if Config.HEADLESS_MODE:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")

        driver = webdriver.Chrome(options=options)
        driver.set_window_size(1920, 1080)
    with allure.step(f"Navigate to the base URL: {Config.BASE_UI_URL}"):
        driver.get(Config.BASE_UI_URL)

    yield driver
    with allure.step("Quit WebDriver"):
        driver.quit()


@pytest.fixture(scope="function")
def login_user(init_driver):
    events_page = EventsPage(init_driver)

    events_page.header.click_sign_in()
    events_page.login_modal.fill_login_form(Config.USER_EMAIL, Config.USER_PASSWORD)
    events_page.login_modal.click_sbt_btn()
    events_page.login_modal.wait_until_closed()

    events_page.header.navigate_events_page()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == 'call' and report.failed:
        driver = item.funcargs.get('init_driver')

        if driver:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="Screenshot_on_Failure",
                attachment_type=allure.attachment_type.PNG
            )
