import unittest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
from selenium.webdriver.support import expected_conditions as EC
import os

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


    def login_user(self, email=None, password=None):
        login_email = email if email is not None else self.USER_EMAIL
        logis_pass = password if password is not None else self.USER_PASSWORD

        sign_in_selector = ".header_navigation-menu-right-list > .header_sign-in-link"
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, sign_in_selector))).click()

        email_field = self.wait.until(EC.visibility_of_element_located((By.ID, "email")))
        password_field = self.driver.find_element(By.ID, "password")

        if not self.USER_EMAIL or not self.USER_PASSWORD:
            raise ValueError("Email or Password not found in .env file!")

        email_field.send_keys(login_email)
        password_field.send_keys(logis_pass)

        if email is None and password is None: # Якщо тест негативний ми пропукаємо клік по кнопці входу
            sign_in_button_xpath = "//button[@type='submit']"
            sign_in_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, sign_in_button_xpath)))

            sign_in_button.click()
            self.wait.until(EC.invisibility_of_element_located((By.XPATH, "//app-auth-modal")))
            self.driver.get("https://www.greencity.cx.ua/#/greenCity/events")
        else:
            pass

    def test_tc1_events_page_loads(self):
        #Precondition - User is logged in
        self.login_user()

        create_event_btn = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//button[@class='secondary-global-button m-btn']")))
        create_event_btn.click()

        page_title = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//h3[@class='ng-star-inserted']"))).text
        self.assertTrue("Створити подію" in page_title)


    def test_tc2_page_view(self):
        event_container = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "event-list")))

        list_view_xpath = "//em[@class='fa fa-bars']"
        list_view_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, list_view_xpath)))
        list_view_btn.click()

        event_container = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//div[@class='event-list ng-star-inserted list-view']")))
        self.assertIn("list-view", event_container.get_attribute("class"))

        grid_view_xpath = "//em[@class='fa fa-th-large']"
        grid_view_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, grid_view_xpath)))
        grid_view_btn.click()

        self.assertNotIn("list-view", event_container.get_attribute("class"))

    def test_tc3_event_details(self):
        card_title_xpath = "//p[@class='event-name']"
        event_title_element = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, card_title_xpath)
        ))
        expected_title = event_title_element.text
        print(f"Очікуваний заголовок: {expected_title}")

        more_btn_xpath = "//div[@class='btn-group']/button[contains(@class, 'secondary-global-button')]"
        more_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, more_btn_xpath)))
        more_btn.click()

        actual_title_element_xpath = "//div[@class='event-title']"
        actual_title_element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, actual_title_element_xpath)))
        actual_title = actual_title_element.text
        self.assertEqual(expected_title, actual_title)

    def test_tc4_negative_create_event(self):
        # Precondition - User is logged in
        self.login_user()

        create_btn_locator = (By.CSS_SELECTOR, ".secondary-global-button.m-btn")
        create_btn = self.wait.until(EC.element_to_be_clickable(create_btn_locator))
        create_btn.click()

        title_field_locator = (By.XPATH, "//input[@formcontrolname='title']")
        title_field = self.wait.until(EC.visibility_of_element_located(title_field_locator))
        title_field.send_keys("Test Event Title Only")

        sbt_btn_locator = (By.XPATH, "//button[@class='primary-global-button submit-buttons']")
        publish_btn = self.driver.find_element(*sbt_btn_locator)
        self.assertFalse(publish_btn.is_enabled())

    def test_tc5_login_paremetrized(self):
        data = [["email", "pass"], ["email", ""], ["", "pass"]]
        for e, p in data:
            with self.subTest(email=e, password=p): # Ізлолюємо кожен тест
                self.login_user(email=e, password=p)
                auth_modal = self.driver.find_elements(By.XPATH, "//app-auth-modal")
                self.assertTrue(len(auth_modal) > 0, f"Модалка зникла для даних: {e}, {p}")# Перевіряємо чи ми остались на модалці
                self.driver.refresh()




if __name__ == "__main__":
    unittest.main()