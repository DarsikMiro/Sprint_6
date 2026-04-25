from selenium.webdriver.common.by import By


class MainPageLocators:

    # Вопросы о важном и ответы
    questions = (By.CLASS_NAME, "accordion")

    def get_question_locator(self, index):
        return (By.ID, f"accordion__heading-{index}")

    def get_answer_locator(self, index):
        return (By.ID, f"accordion__panel-{index}")
