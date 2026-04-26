import allure
from data import Urls
from pages.check_logo import CheckLogo


class TestCheckLogo:
    @allure.title('Проверка URL Логотипа "Самокат"')
    @allure.description(
        "Проверяем, что при клике на логотип Самоката, попадёшь на главную страницу Самоката"
    )
    def test_scooter_logo(self, driver):
        scooter_logo = CheckLogo(driver)
        scooter_logo.click_scooter_button()
        current_url = scooter_logo.get_current_url()
        assert current_url == Urls.MAIN_URL

    @allure.title('Проверка URL Логотипа "Яндекс"')
    @allure.description(
        "Проверяем, что при клике на логотип Яндекса, в новом окне через редирект откроется главная страница Дзена"
    )
    def test_yandex_url(self, driver):
        yandex_logo = CheckLogo(driver)
        yandex_logo.click_yandex_button()
        current_url = yandex_logo.check_yandex_open_dzen()
        assert Urls.DZEN_PAGE in current_url
