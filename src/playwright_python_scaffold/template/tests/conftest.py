from pathlib import Path

from playwright.sync_api import Page
import pytest


@pytest.fixture
def demo_page(page: Page) -> Page:
    demo = Path(__file__).parent / "fixtures" / "demo.html"
    page.goto(demo.resolve().as_uri())
    return page
