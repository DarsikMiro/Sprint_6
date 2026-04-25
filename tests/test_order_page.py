import allure
import pytest
import constants
from constants import *
from pages.order_page import OrderPage


class TestOrderPage:
    @allure.title("Проверка позитивного сценария заказа самоката")
    @allure.description(
        "Проверяем весь флоу позитивного сценария с двумя наборами данных"
    )
    @pytest.mark.parametrize(
        "button_position, order_data, color",
        [
            ("top", constants.FIRST_ORDER, "black"),
            ("bottom", constants.SECOND_ORDER, "grey"),
        ],
        ids=[
            "Заказ через верхнюю кнопку, черный цвет",
            "Заказ через нижнюю кнопку, серый цвет",
        ],
    )
    def test_order_flow(self, driver, button_position, order_data, color):
        order_page = OrderPage(driver)

        # Шаг 1: Клик по кнопке "Заказать"
        if button_position == "top":
            order_page.click_top_button()
        else:
            order_page.click_bottom_button()

        # Шаг 2: Заполнение формы первого этапа
        order_page.fill_first_step(
            name=order_data["name"],
            surname=order_data["surname"],
            address=order_data["address"],
            metro_station=order_data["metro"],
            phone=order_data["phone"],
        )

        # Шаг 3: Переход ко второму этапу
        order_page.click_button_next()

        # Шаг 4: Заполнение формы второго этапа
        order_page.date_of_delivery(order_data["date"])
        order_page.rental_time("сутки")

        # Выбор цвета в зависимости от параметра
        if color == "black":
            order_page.checkbox_black_color()
        else:
            order_page.checkbox_grey_color()

        order_page.comment_for_courier(order_data["comment"])

        # Шаг 5: Подтверждение заказа
        order_page.click_button_order()
        order_page.click_button_confirmations()

        # Шаг 6: Проверка успешного создания заказа
        assert order_page.is_order_confirmed(), "Заказ не был оформлен"
