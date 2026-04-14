import os
import unittest

from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from pages.create_event_page import CreateEventPage
from pages.event_details_page import EventDetailsPage
from pages.events_page import EventsPage

load_dotenv()


class TestGreenCityEventsPage(unittest.TestCase):
    BASE_URL = "https://www.greencity.cx.ua/#/greenCity/events"
    USER_EMAIL = os.getenv("GC_EMAIL")
    USER_PASSWORD = os.getenv("GC_PASSWORD")

    def setUp(self):
        options = webdriver.ChromeOptions()

        self.driver = webdriver.Chrome(options=options)

        self.wait = WebDriverWait(self.driver, 10)
        self.driver.maximize_window()
        self.driver.get(self.BASE_URL)

    def tearDown(self):
        self.driver.quit()

    def login_user(self, page: BasePage, email=None, password=None):
        login_email = email if email is not None else self.USER_EMAIL
        logis_pass = password if password is not None else self.USER_PASSWORD

        if not self.USER_EMAIL or not self.USER_PASSWORD:
            raise ValueError("Email or Password not found in .env file!")

        page.header.click_sign_in()
        page.login_modal.fill_login_form(login_email, logis_pass)

        if email is None and password is None:  # Якщо тест негативний ми пропукаємо клік по кнопці входу
            page.login_modal.click_sbt_btn()

            page.wait.until(EC.invisibility_of_element_located((By.TAG_NAME, "app-auth-modal")))
            page.header.navigate_events_page()
        else:
            pass

    def test_tc1_events_page_loads(self):
        events_page = EventsPage(self.driver)
        # Precondition - User is logged in
        self.login_user(events_page)

        events_page.click_create_event_btn()
        create_page = CreateEventPage(self.driver)

        page_title = create_page.get_page_title()
        self.assertTrue("Створити подію" or "Create event" in page_title)

    def test_tc2_page_view(self):
        events_page = EventsPage(self.driver)

        events_page.switch_to_list_view()
        self.assertIn("list-view", events_page.get_event_container_class())

        events_page.switch_to_grid_view()
        self.assertNotIn("list-view", events_page.get_event_container_class())

    def test_tc3_event_details(self):
        events_page = EventsPage(self.driver)
        first_card = events_page.get_all_events_cards()[0]
        first_card_title = first_card.get_card_title()
        print(f"Очікуваний заголовок: {first_card_title}")
        first_card.click_more_btn()

        event_details_page = EventDetailsPage(self.driver)
        main_page_title = event_details_page.get_event_page_title().text

        self.assertEqual(first_card_title, main_page_title)

    def test_tc4_negative_create_event(self):
        events_page = EventsPage(self.driver)

        # Precondition - User is logged in
        self.login_user(events_page)
        events_page.click_create_event_btn()

        create_event_page = CreateEventPage(self.driver)
        create_event_page.fill_title_field("Test Event Title Only")
        res = create_event_page.is_publish_button_enabled()

        self.assertFalse(res)

    def test_tc5_login_validation_parametrized(self):
        data = [["email", "pass"], ["email", ""], ["", "pass"]]
        events_page = EventsPage(self.driver)
        for e, p in data:
            with self.subTest(email=e, password=p):  # Ізлолюємо кожен тест
                self.login_user(events_page, email=e, password=p)

                is_btn_enabled = events_page.login_modal.is_sbt_btn_enabled()
                self.assertFalse(is_btn_enabled)
                self.driver.refresh()


if __name__ == "__main__":
    unittest.main()
