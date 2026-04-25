import pytest
from selenium import webdriver
import constants


@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Firefox()
    driver.get(constants.MAIN_URL)
    driver.maximize_window()
    yield driver
    driver.quit()
