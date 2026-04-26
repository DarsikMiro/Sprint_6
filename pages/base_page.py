import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.base_page_locators import BasePageLocators as locators
from data import TestData


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TestData.TIMEOUT)

    @allure.step("Поиск элемента")
    def find_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Клик по элементу")
    def click_to_element(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Ввод текста в поле ввода")
    def add_text_to_element(self, locator, text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)

    @allure.step("Получить текст элемента")
    def get_text_from_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    @staticmethod
    def format_locator(locator, value):
        return locator[0], locator[1].format(value)

    @allure.step("Скролл страницы до нужного элемента")
    def scroll_to_element(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step(
        "Переключиться на другую вкладку и дождаться окончания загрузки страницы"
    )
    def change_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])
        self.wait.until(lambda driver: driver.current_url != "about:blank")

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Клик на кнопку принятия cookies")
    def accept_cookies(self):
        self.click_to_element(locators.ACCEPT_COOKIES_BUTTON)
