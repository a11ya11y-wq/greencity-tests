import pytest

from pages.create_event_page import CreateEventPage
from pages.event_details_page import EventDetailsPage
from pages.events_page import EventsPage


def test_tc1_events_page_loads(init_driver, login_user):
    events_page = EventsPage(init_driver)
    events_page.click_create_event_btn()
    create_page = CreateEventPage(init_driver)

    page_title = create_page.get_page_title()
    assert "Створити подію" or "Create event" in page_title


def test_tc2_page_view(init_driver):
    events_page = EventsPage(init_driver)

    events_page.switch_to_list_view()
    assert "list-view" in events_page.get_event_container_class()

    events_page.switch_to_grid_view()
    assert "list-view" not in events_page.get_event_container_class()


def test_tc3_event_details(init_driver):
    events_page = EventsPage(init_driver)
    first_card = events_page.get_all_events_cards()[0]
    first_card_title = first_card.get_card_title()
    print(f"Очікуваний заголовок: {first_card_title}")
    first_card.click_more_btn()

    event_details_page = EventDetailsPage(init_driver)
    main_page_title = event_details_page.get_event_page_title().text

    assert first_card_title == main_page_title


def test_tc4_negative_create_event(init_driver, login_user):
    events_page = EventsPage(init_driver)
    events_page.click_create_event_btn()

    create_event_page = CreateEventPage(init_driver)
    create_event_page.fill_title_field("Test Event Title Only")
    res = create_event_page.is_publish_button_enabled()

    assert res == False


@pytest.mark.parametrize("e, p", [
    ("email", "pass"),
    ("email", ""),
    ("", "pass")
])
def test_tc5_login_validation_parametrized(init_driver, e, p):
    from pages.events_page import EventsPage
    events_page = EventsPage(init_driver)

    events_page.header.click_sign_in()
    events_page.login_modal.fill_login_form(e, p)

    sbt_btn_status = events_page.login_modal.is_sbt_btn_enabled()
    assert sbt_btn_status == False
