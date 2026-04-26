import allure
from locators.check_logo_locators import CheckLogoLocators
from pages.base_page import BasePage


class CheckLogo(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = CheckLogoLocators()

    @allure.step("Клик по лого 'Самокат'")
    def click_scooter_button(self):
        self.click_to_element(self.locators.scooter_logo)

    @allure.step("Клик по лого 'Яндекс'")
    def click_yandex_button(self):
        self.click_to_element(self.locators.yandex_logo)

    @allure.step("Переключение на новую вкладку и получение URL")
    def check_yandex_open_dzen(self):
        self.change_tab()
        return self.get_current_url()
