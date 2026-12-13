
from pages.login_page import LoginPage
import pytest


def test_login(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    assert login.is_products_page_displayed()


def test_invalid_login(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.login("wrong_user", "wrong_password")

    error = login.get_error_message()

    assert "Username and password do not match" in error


@pytest.mark.parametrize("username, password", [
    ("wrong_user", "wrong_password"),
    ("standard_user", "wrong_password"),
    ("wrong_user", "secret_sauce")
])
def test_invalid_login_multiple_credentials(driver, username, password):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.login(username, password)

    error = login.get_error_message()

    assert "Username and password do not match" in error
