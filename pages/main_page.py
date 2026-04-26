import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = MainPageLocators()

    @allure.step("Клик по вопросу")
    def click_question(self, index):
        locator = self.locators.get_question_locator(index)
        self.scroll_to_element(locator)
        self.click_to_element(locator)

    @allure.step("Получение текста ответа")
    def get_answer_text(self, index):
        locator = self.locators.get_answer_locator(index)
        return self.get_text_from_element(locator)
