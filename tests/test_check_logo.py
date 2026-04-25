import allure
import constants
from pages.check_logo import CheckLogo


class TestCheckLogo:
    @allure.title('Проверка URL Логотипа "Самокат"')
    @allure.description(
        "Проверяем, что при клике на логотип Самоката, попадёшь на главную страницу Самоката"
    )
    def test_scooter_logo(self, driver):
        scooter_logo = CheckLogo(driver)
        scooter_logo.click_order_button()
        scooter_logo.click_scooter_button()
        assert driver.current_url == constants.MAIN_URL

    @allure.title('Проверка URL Логотипа "Яндекс"')
    @allure.description(
        "Проверяем, что при клике на логотип Яндекса, в новом окне через редирект откроется главная страница Дзена"
    )
    def test_yandex_url(self, driver):
        yandex_logo = CheckLogo(driver)
        yandex_logo.click_order_button()
        yandex_logo.click_yandex_button()
        yandex_logo.switching_to_the_tab(driver)
        yandex_logo.wait_for_page_load()
        assert driver.current_url == constants.DZEN_PAGE
