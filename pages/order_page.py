import allure
from pages.base_page import BasePage
from selenium.webdriver.common.keys import Keys
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.locators = OrderPageLocators()

    @allure.step("Заполнение полей на первом этапе заказа")
    def fill_first_step(self, name, surname, address, metro_station, phone):
        self.add_text_to_element(self.locators.name_input, name)
        self.add_text_to_element(self.locators.surname_input, surname)
        self.add_text_to_element(self.locators.address_input, address)
        self.add_text_to_element(self.locators.metro_dropdown, metro_station)
        self.click_to_element(self.locators.metro_station_choice)
        self.add_text_to_element(self.locators.number_input, phone)

    @allure.step('Клик по кнопке "Далее" в форме информации о пользователе')
    def click_button_next(self):
        self.click_to_element(self.locators.next_button)

    @allure.step("Заполнение полей на втором этапе заказа")
    def fill_second_step(self, day, comment):
        self.click_to_element(self.locators.date_input)
        self.find_element(self.locators.date_input).send_keys(Keys.ENTER)
        self.click_to_element(self.locators.period_dropdown)
        self.click_to_element(self.format_locator(self.locators.period_select, day))
        self.click_to_element(self.locators.black_color)
        self.click_to_element(self.locators.grey_color)
        self.add_text_to_element(self.locators.comment_input, comment)

    @allure.step("Подтверждение заказа")
    def confirm(self):
        self.click_to_element(self.locators.order_button)
        self.click_to_element(self.locators.confirm_button)

    @allure.step("Проверка окна подтверждения заказа")
    def is_order_confirmed(self):
        self.find_element(self.locators.confirm_window)
        return self.get_text_from_element(self.locators.confirm_window)
