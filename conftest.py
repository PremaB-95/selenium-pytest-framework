# import pytest
# from selenium import webdriver

# @pytest.fixture
# def driver():
#     browser = webdriver.Firefox()
#     yield browser
#     browser.quit()



import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless")

    browser = webdriver.Firefox(options=options)

    yield browser

    browser.quit()
