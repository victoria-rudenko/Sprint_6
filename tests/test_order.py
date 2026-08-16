from pages.order_page import OrderPage


class TestOrder:

    def test_order_first_button(self, driver):
        driver.get('https://qa-scooter.education-services.ru/')
        order_page = OrderPage(driver)
        order_page.wait_for_page_load()
        order_page.click_first_button()
        order_page.set_name('Абра')
        order_page.set_surname('Кадабра')
        order_page.set_address('Анкара')
        order_page.set_phone('98876556490')
        order_page.set_station('Черкизовская')
        order_page.click_next_button()
        order_page.set_date('01.01.2027')
        order_page.set_duration()
        order_page.set_color()
        order_page.set_comment('Проезд во двор с улицы 5 Авеню')
        order_page.click_final_order_button()
        order_page.click_confirm_yes_button()

    def test_order_second_button(self, driver):
        driver.get('https://qa-scooter.education-services.ru/')
        order_page = OrderPage(driver)
        order_page.wait_for_page_load()
        order_page.click_second_button()
        order_page.set_name('Филипп')
        order_page.set_surname('Киркоров')
        order_page.set_address('Анкара')
        order_page.set_phone('98876556498')
        order_page.set_station('Черкизовская')
        order_page.click_next_button()
        order_page.set_date('02.02.2027')
        order_page.set_duration()
        order_page.set_color()
        order_page.set_comment('Мне со стразами модель')
        order_page.click_final_order_button()
        order_page.click_confirm_yes_button()

    def test_yandex_logo_opens_new_tab(self, driver):
        """
        Тест, проверяющий, что клик по логотипу Яндекса открывает новое окно с ya.ru.
        """
        driver.get('https://qa-scooter.education-services.ru/')
        order_page = OrderPage(driver)
        order_page.wait_for_page_load()
        # Вызываем метод, который выполняет клик и проверку
        order_page.click_yandex_logo_and_verify_new_window()
