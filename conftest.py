import pytest
from playwright.sync_api import Playwright
from pages.login_page import LoginPage
from utils.ReadDataFromPropertiesFile import load_properties


@pytest.fixture(scope="session")
def browser(playwright:Playwright):
    prop_dict = load_properties()
    browser_name = prop_dict.get('browser')

    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False,args=["--start-maximized"])
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False,args=["--start-maximized"])
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()
    browser.close()

@pytest.fixture()
def page_with_base_url(browser):
    prop_dict = load_properties()
    base_url = prop_dict.get("base_url")
    browser.goto(base_url)
    browser.set_default_timeout(10000)
    return browser

@pytest.fixture()
def login_page(page_with_base_url):
    page=page_with_base_url
    prop_dict = load_properties()
    username = prop_dict.get("username")
    password = prop_dict.get("password")

    login_page_obj = LoginPage(page)
    login_page_obj.login(username, password)
    return login_page_obj

