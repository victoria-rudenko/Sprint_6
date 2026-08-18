import allure
from pages.order_page import OrderPage
from config.urls import BASE_URL


class TestOrder:

    @allure.title("Оформление заказа через первую кнопку 'Заказать'")
    def test_order_first_button(self, driver):
        driver.get(BASE_URL)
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
        order_page.verify_order_confirmation_modal_is_visible()
        # assert находится в методе order_page.verify_order_confirmation_modal_is_visible()

    @allure.title("Оформление заказа через вторую кнопку 'Заказать'")
    def test_order_second_button(self, driver):
        driver.get(BASE_URL)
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
        order_page.verify_order_confirmation_modal_is_visible()
        # assert находится в методе order_page.verify_order_confirmation_modal_is_visible()

    @allure.title("Клик по логотипу Яндекса открывает новое окно ya.ru")
    def test_yandex_logo_opens_new_tab(self, driver):
        driver.get(BASE_URL)
        order_page = OrderPage(driver)
        order_page.wait_for_page_load()
        order_page.click_yandex_logo_and_verify_new_window()
        # assert находится в методе order_page.click_yandex_logo_and_verify_new_window()