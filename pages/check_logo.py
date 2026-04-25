import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import constants
from constants import TIMEOUT
from locators.check_logo_locators import CheckLogoLocators
from locators.order_page_locators import OrderPageLocators


class CheckLogo:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)
        self.locators = CheckLogoLocators()

    @allure.step("Клик по кнопке Заказать в хедере")
    def click_order_button(self):
        self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.top_order_button)
        ).click()
        return self

    @allure.step("Клик по лого 'Самокат'")
    def click_scooter_button(self):
        self.wait.until(
            EC.element_to_be_clickable(CheckLogoLocators.scooter_logo)
        ).click()
        return self

    @allure.step("Клик по лого 'Яндекс'")
    def click_yandex_button(self):
        self.wait.until(
            EC.element_to_be_clickable(CheckLogoLocators.yandex_logo)
        ).click()
        return self

    @allure.step("Переключение вкладки")
    def switching_to_the_tab(self, driver):
        driver.switch_to.window(driver.window_handles[1])
        return self

    @allure.step("Ожидание загрузки страницы")
    def wait_for_page_load(self):
        self.wait.until(EC.url_to_be(constants.DZEN_PAGE))
        return self
