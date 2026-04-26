from selenium.webdriver.common.by import By


class OrderPageLocators:

    # Кнопки "Заказать"
    top_order_button = (
        By.XPATH,
        "//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']",
    )
    bottom_order_button = (
        By.XPATH,
        "//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']",
    )

    # Поля ввода
    name_input = (By.XPATH, '//input[@placeholder="* Имя"]')
    surname_input = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    address_input = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    number_input = (
        By.XPATH,
        '//input[@placeholder="* Телефон: на него позвонит курьер"]',
    )
    date_input = (By.XPATH, '//input[@placeholder="* Когда привезти самокат"]')
    comment_input = (By.XPATH, '//input[@placeholder="Комментарий для курьера"]')

    # Выбор станции метро
    metro_dropdown = (By.XPATH, '//input[@placeholder="* Станция метро"]')
    metro_station_choice = (By.XPATH, "//li[@data-index='0']")

    # Срок аренды
    period_dropdown = (By.CSS_SELECTOR, "div.Dropdown-placeholder")
    period_select = (
        By.XPATH,
        '//div[contains(@class, "Dropdown-option") and contains(text(), "{}")]',
    )

    # Цвет самоката
    black_color = (By.ID, "black")
    grey_color = (By.ID, "grey")

    # Кнопки
    next_button = (By.XPATH, "//button[text()='Далее']")
    order_button = (
        By.XPATH,
        "//div[contains(@class, 'Order_Buttons')]/button[text()='Заказать']",
    )
    confirm_button = (By.XPATH, "//button[text()='Да']")

    # Подтверждение заказа
    confirm_window = (By.XPATH, "//div[contains(text(), 'Заказ оформлен')]")
