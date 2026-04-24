import allure
import pytest

from pages.create_event_page import CreateEventPage
from pages.event_details_page import EventDetailsPage
from pages.events_page import EventsPage


@allure.epic("UI Testing: GreenCity")
@allure.feature("Events Management")
class TestEventsPage:

    @allure.story("Navigation and Page Loading")
    @allure.title("TC1: Verify 'Create Event' page loading")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_tc1_events_page_loads(self, init_driver, login_user):
        events_page = EventsPage(init_driver)

        events_page.click_create_event_btn()

        create_page = CreateEventPage(init_driver)
        with allure.step("Verify that the page title is displayed correctly"):
            page_title = create_page.get_page_title()
            assert page_title in ["Створити подію", "Create event"]
        allure.attach(init_driver.get_screenshot_as_png(), name="Create_Event_Page",
                      attachment_type=allure.attachment_type.PNG)

    @allure.story("UI Components")
    @allure.title("TC2: Toggle between List and Grid views")
    @allure.severity(allure.severity_level.NORMAL)
    def test_tc2_page_view(self, init_driver):
        events_page = EventsPage(init_driver)

        events_page.switch_to_list_view()
        assert "list-view" in events_page.get_event_container_class()
        allure.attach(init_driver.get_screenshot_as_png(), name="List_View", attachment_type=allure.attachment_type.PNG)

        events_page.switch_to_grid_view()
        assert "list-view" not in events_page.get_event_container_class()
        allure.attach(init_driver.get_screenshot_as_png(), name="Grid_View", attachment_type=allure.attachment_type.PNG)

    @allure.story("Event Details")
    @allure.title("TC3: Verify event title consistency on details page")
    @allure.severity(allure.severity_level.NORMAL)
    def test_tc3_event_details(self, init_driver):
        events_page = EventsPage(init_driver)

        with allure.step("Get title from the first event card"):
            first_card = events_page.get_all_events_cards()[0]
            first_card_title = first_card.get_card_title()
            allure.attach(first_card_title, name="Expected Event Title", attachment_type=allure.attachment_type.TEXT)

        with allure.step(f"Navigate to details of event: {first_card_title}"):
            first_card.click_more_btn()

        event_details_page = EventDetailsPage(init_driver)

        with allure.step("Compare card title with main title on details page"):
            main_page_title = event_details_page.get_event_page_title().text
            assert first_card_title == main_page_title
        allure.attach(init_driver.get_screenshot_as_png(), name="Event_Details_Page",
                      attachment_type=allure.attachment_type.PNG)

    @allure.story("Input Validation")
    @allure.title("TC4: Negative - Publish button disabled for incomplete form")
    @allure.severity(allure.severity_level.MINOR)
    def test_tc4_negative_create_event(self, init_driver, login_user):
        events_page = EventsPage(init_driver)

        with allure.step("Navigate to Create Event page"):
            events_page.click_create_event_btn()

        create_event_page = CreateEventPage(init_driver)

        create_event_page.fill_title_field("Test Event Title Only")

        res = create_event_page.is_publish_button_enabled()
        assert res == False
        allure.attach(init_driver.get_screenshot_as_png(), name="Create_Event_Incomplete_Form",
                      attachment_type=allure.attachment_type.PNG)

    @allure.story("Login Form Validation")
    @allure.title("TC5: Login button state validation with parameters")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("e, p", [
        ("email", "pass"),
        ("email", ""),
        ("", "pass")
    ], ids=["invalid_email", "empty_password", "empty_email"])
    def test_tc5_login_validation_parametrized(self, init_driver, e, p):
        events_page = EventsPage(init_driver)

        with allure.step("Open Login modal"):
            events_page.header.click_sign_in()

        events_page.login_modal.fill_login_form(e, p)

        sbt_btn_status = events_page.login_modal.is_sbt_btn_enabled()
        assert sbt_btn_status == False
        allure.attach(init_driver.get_screenshot_as_png(), name=f"Login_Validation_{e}_{p}",
                      attachment_type=allure.attachment_type.PNG)
