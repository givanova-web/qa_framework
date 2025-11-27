from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.login("student", "Password123")

    assert login_page.is_login_successful(), "Login should be successful with valid credentials"
