from pages.login_page import LoginPage


def test_valid_login(login_page: LoginPage):
    title = login_page.get_page_title()
    assert "Manager" in title
