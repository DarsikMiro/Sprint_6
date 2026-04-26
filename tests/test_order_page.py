import allure
import pytest
from data import TestData
from pages.order_page import OrderPage
from locators.order_page_locators import OrderPageLocators


class TestOrderPage:
    @allure.title("Проверка позитивного сценария заказа самоката")
    @allure.description(
        "Проверяем весь флоу позитивного сценария с двумя наборами данных"
    )
    @pytest.mark.parametrize(
        "button_position, order_data",
        [
            (OrderPageLocators.top_order_button, TestData.FIRST_ORDER),
            (OrderPageLocators.bottom_order_button, TestData.SECOND_ORDER),
        ],
        ids=[
            "Заказ через верхнюю кнопку",
            "Заказ через нижнюю кнопку",
        ],
    )
    def test_order_flow(self, driver, button_position, order_data):
        order_page = OrderPage(driver)
        order_page.accept_cookies()

        # Клик по кнопке Заказать
        order_page.click_to_element(button_position)

        # Заполнение полей на первом этапе заказа
        order_page.fill_first_step(
            name=order_data["name"],
            surname=order_data["surname"],
            address=order_data["address"],
            metro_station=order_data["metro"],
            phone=order_data["phone"],
        )

        # Переход ко второму этапу
        order_page.click_button_next()

        # Заполнение формы второго этапа
        order_page.fill_second_step(
            day=order_data["day"], comment=order_data["comment"]
        )

        # Подтверждение заказа
        order_page.confirm()

        # Проверка успешного создания заказа
        assert "Заказ оформлен" in order_page.is_order_confirmed()
