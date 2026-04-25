import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from constants import TIMEOUT
from locators.main_page_locators import MainPageLocators


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)
        self.locators = MainPageLocators()

    @allure.step("Скролл к вопросам")
    def scroll_to_question(self, driver):
        element = self.wait.until(
            EC.presence_of_element_located(self.locators.questions)
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", element)
        return self

    @allure.step("Клик по вопросу")
    def click_question(self, index):
        locator = self.locators.get_question_locator(index)
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        return self

    @allure.step("Получение текста ответа")
    def get_answer_text(self, index):
        locator = self.locators.get_answer_locator(index)
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    @allure.step("Проверка отображения ответа")
    def is_answer_displayed(self, index):
        locator = self.locators.get_answer_locator(index)
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False
