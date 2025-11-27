from pages.login_page import LoginPage

def test_invalid_username(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.login("wrongUser", "Password123")

    assert login_page.is_error_displayed(), "Error message should appear for invalid username"

def test_invalid_password(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.login("student", "WrongPassword")

    assert login_page.is_error_displayed(), "Error message should appear for wrong password"

def test_empty_fields(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.login("", "")

    assert login_page.is_error_displayed(), "Error massage should appear for empty field"