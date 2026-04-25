import pytest
import allure
from constants import *
from pages.main_page import MainPage


class TestQuestions:
    @allure.title('Проверка выпадающего списка в разделе "Вопросы о важном"')
    @allure.description(
        "Проверяем, что по клику на стрелочку с вопросом, открывается соответствующий текст ответа"
    )
    @pytest.mark.parametrize("index, answer", QUESTIONS_AND_ANSWERS_LIST)
    def test_check_question_and_answer(self, driver, index, answer):
        main_page = MainPage(driver)
        main_page.scroll_to_question(driver)
        main_page.click_question(index)
        answer_text = main_page.get_answer_text(index)
        assert answer_text == answer
