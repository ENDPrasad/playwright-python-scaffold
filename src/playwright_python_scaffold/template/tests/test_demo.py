from playwright.sync_api import Page, expect


def test_demo_title(demo_page: Page) -> None:
    expect(demo_page).to_have_title("Playwright demo")


def test_button_reveals_message(demo_page: Page) -> None:
    message = demo_page.get_by_text("Button clicked")
    expect(message).to_be_hidden()
    demo_page.get_by_role("button", name="Show message").click()
    expect(message).to_be_visible()


def test_form_submission(demo_page: Page) -> None:
    demo_page.get_by_role("textbox", name="Name").fill("Ada")
    demo_page.get_by_role("button", name="Submit").click()
    expect(demo_page.get_by_role("status")).to_have_text("Hello, Ada!")
