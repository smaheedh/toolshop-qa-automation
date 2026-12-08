import re
from playwright.sync_api import Page, expect

def test_homepage_loads(page: Page):
    page.goto("https://practicesoftwaretesting.com")
    expect(page).to_have_url(re.compile("practicesoftwaretesting"))