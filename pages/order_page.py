import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from constants import TIMEOUT
from locators.order_page_locators import OrderPageLocators


class OrderPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)
        self.locators = OrderPageLocators()

    @allure.step("Клик по кнопке Заказать в хедере")
    def click_top_button(self):
        self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.top_order_button)
        ).click()
        return self

    @allure.step("Клик по кнопке Заказать в центре страницы")
    def click_bottom_button(self):
        element = self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.bottom_order_button)
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        element.click()
        return self

    @allure.step("Заполнение поля Имя")
    def user_name(self, name):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.name_input)
        ).send_keys(name)
        return self

    @allure.step("Заполнение поля Фамилия")
    def user_last_name(self, surname):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.surname_input)
        ).send_keys(surname)
        return self

    @allure.step("Заполнение поля Адрес")
    def user_address(self, address):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.address_input)
        ).send_keys(address)
        return self

    @allure.step("Выбор станции метро")
    def metro(self, metro):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.metro_dropdown)
        ).send_keys(metro)
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.metro_station)
        ).click()
        return self

    @allure.step("Заполнение поля Телефон")
    def user_phone(self, phone):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.number_input)
        ).send_keys(phone)
        return self

    @allure.step('Клик по кнопке "Далее" в форме информации о пользователе')
    def click_button_next(self):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.next_button)
        ).click()
        return self

    @allure.step("Заполнение поля Дата доставки")
    def date_of_delivery(self, data):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.date_input)
        ).send_keys(data, Keys.ENTER)
        return self

    @allure.step("Заполнение поля Время аренды")
    def rental_time(self, day):
        self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.period_dropdown)
        ).click()
        period_locator = (
            OrderPageLocators.period_select[0],
            OrderPageLocators.period_select[1].format(day),
        )
        self.wait.until(EC.element_to_be_clickable(period_locator)).click()
        return self

    @allure.step("Выбор черного цвета")
    def checkbox_black_color(self):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.black_color)
        ).click()
        return self

    @allure.step("Выбор серого цвета")
    def checkbox_grey_color(self):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.grey_color)
        ).click()
        return self

    @allure.step("Заполнение поля Комментарии к заказу")
    def comment_for_courier(self, comment):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.comment_input)
        ).send_keys(comment)
        return self

    @allure.step("Клик по кнопке Заказать")
    def click_button_order(self):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.order_button)
        ).click()
        return self

    @allure.step("Клик по кнопке 'Да' в окне подтверждения заказа")
    def click_button_confirmations(self):
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.confirm_button)
        ).click()
        return self

    @allure.step("Заполнение полей на первом этапе заказа")
    def fill_first_step(self, name, surname, address, metro_station, phone):
        self.user_name(name)
        self.user_last_name(surname)
        self.user_address(address)
        self.metro(metro_station)
        self.user_phone(phone)
        return self

    @allure.step("Заполнение полей на первом этапе заказа")
    def fill_second_step(self, data, rental_day, comment):
        self.click_button_next()
        self.date_of_delivery(data)
        self.rental_time(rental_day)
        self.comment_for_courier(comment)
        return self

    @allure.step("Подтверждение заказа")
    def confirm(self):
        self.click_button_order()
        self.click_button_confirmations()
        return self

    @allure.step("Проверка окна подтверждения заказа")
    def is_order_confirmed(self):
        """Проверяет, что появилось окно с подтверждением заказа"""
        confirm_element = self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.confirm_window)
        )
        return "Заказ оформлен" in confirm_element.text
