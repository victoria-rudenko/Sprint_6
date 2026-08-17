from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from config.urls import YA_URL
import allure


class OrderPage(BasePage):

    first_order_button = [By.XPATH, "(//button[text()='Заказать'])[1]"]
    second_order_button = [By.XPATH, "(//button[text()='Заказать'])[2]"]
    name = [By.XPATH, "//input[@placeholder='* Имя']"]
    surname = [By.XPATH, "//input[@placeholder='* Фамилия']"]
    address = [By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']"]
    phone = [By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']"]
    next_button = [By.XPATH, "//button[text()='Далее']"]
    date = [By.XPATH, "//input[@placeholder='* Когда привезти самокат']"]
    duration = [By.XPATH, "//div[contains(text(), '* Срок аренды')]"]
    color = [By.XPATH, "//input[@type='checkbox' and @id='grey']"]
    comment = [By.XPATH, "//input[@placeholder='Комментарий для курьера']"]
    final_order_button = (By.CSS_SELECTOR, "button[class='Button_Button__ra12g Button_Middle__1CSJM']")
    station_input = [By.XPATH, "//input[@autocomplete='on' and @placeholder='* Станция метро']"]
    duration_dropdown_trigger = [By.XPATH, "//div[@class='Dropdown-control' and @aria-haspopup='listbox']"]
    duration_option_two_days = [By.XPATH, "//div[@class='Dropdown-option' and text()='двое суток']"]
    duration_menu_container = [By.XPATH, "//div[@class='Dropdown-menu' and @aria-expanded='true']"]
    body_element = [By.TAG_NAME, "body"]
    confirm_yes_button = [By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Да']"]
    order_confirmation_modal_header = [By.CSS_SELECTOR, "div.Order_ModalHeader__3FDaJ"]
    yandex_logo = [By.XPATH, "//img[@src='/assets/ya.svg' and @alt='Yandex']"]

    @allure.step("Клик по первой кнопке 'Заказать'")
    def click_first_button(self):
        self.click_element(self.first_order_button)

    @allure.step("Клик по второй кнопке 'Заказать'")
    def click_second_button(self):
        """
        Прокручивает страницу до второй кнопки 'Заказать',
        и затем кликает.
        """
        self.scroll_to_element(self.second_order_button)
        self.click_element(self.second_order_button)

    @allure.step("Ввод имени: {name}")
    def set_name(self, name):
        self.send_keys_to_element(self.name, name)

    @allure.step("Ввод фамилии: {surname}")
    def set_surname(self, surname):
        self.send_keys_to_element(self.surname, surname)

    @allure.step("Ввод адреса: {address}")
    def set_address(self, address):
        self.send_keys_to_element(self.address, address)

    @allure.step("Ввод телефона: {phone}")
    def set_phone(self, phone):
        self.send_keys_to_element(self.phone, phone)

    @allure.step("Ввод станции метро: {station_name}")
    def set_station(self, station_name):
        station_input_element = self.find_element(self.station_input)
        station_input_element.click()
        station_input_element.send_keys(station_name)
        station_input_element.send_keys(Keys.ARROW_DOWN)
        station_input_element.send_keys(Keys.ENTER)

    @allure.step("Клик по кнопке 'Далее'")
    def click_next_button(self):
        self.click_element(self.next_button)

    @allure.step("Ввод даты: {date_str}")
    def set_date(self, date_str):
        """
        Вводит дату и закрывает календарь, кликнув по телу страницы (body).
        """
        date_input_element = self.find_element(self.date)
        date_input_element.click()
        date_input_element.send_keys(date_str)
        self.click_element(self.body_element)
        print(f"Дата установлена: {date_str}, календарь закрыт кликом по body.")

    @allure.step("Выбор срока аренды: {desired_duration_text}")
    def set_duration(self, desired_duration_text='двое суток'):
        """
        Открывает dropdown "Срок аренды" и выбирает указанную опцию.
        Args:
            desired_duration_text (str): Текст опции, которую нужно выбрать. По умолчанию 'двое суток'.
        """
        self.click_element(self.duration_dropdown_trigger)
        self.wait.until(EC.visibility_of_element_located(self.duration_menu_container))
        option_locator = (By.XPATH, f"//div[@class='Dropdown-option' and text()='{desired_duration_text}']")
        try:
            self.click_element(option_locator)
        except Exception as e:
            raise

    @allure.step("Клик по чекбоксу цвета (серый)")
    def set_color(self):
        self.click_element(self.color)

    @allure.step("Ввод комментария: {comment}")
    def set_comment(self, comment):
        self.send_keys_to_element(self.comment, comment)

    @allure.step("Клик по кнопке завершения заказа")
    def click_final_order_button(self):
        self.click_element(self.final_order_button)

    @allure.step("Клик по кнопке 'Да' в модальном окне подтверждения")
    def click_confirm_yes_button(self):
        """
        Находит кнопку 'Да' во всплывающем окне и кликает по ней.
        """
        self.click_element(self.confirm_yes_button)

    @allure.step("Проверка видимости модального окна подтверждения заказа")
    def verify_order_confirmation_modal_is_visible(self):
        """
        Проверяет видимость заголовка модального окна подтверждения заказа.
        Использует assert для проверки.
        """
        is_visible = self.is_element_visible(self.order_confirmation_modal_header)
        assert is_visible, "Элемент заголовка модального окна не найден или не видим"

    @allure.step("Клик по логотипу Яндекса и проверка открытия нового окна")
    def click_yandex_logo_and_verify_new_window(self):
        """
        Кликает по логотипу Яндекса и проверяет, что открывается новое окно с https://ya.ru/
        """
        original_window_handles = set(self.get_window_handles())
        self.click_element(self.yandex_logo)
        self.wait_for_new_window(len(original_window_handles))

        new_window_handles = set(self.get_window_handles())
        new_window_handle = new_window_handles - original_window_handles

        assert len(new_window_handle) == 1, f"Ожидалось одно новое окно, найдено: {len(new_window_handle)}"

        new_window_handle = list(new_window_handle)[0]
        self.switch_to_window(new_window_handle)

        expected_url_part = YA_URL
        self.wait_until_url_contains(expected_url_part)

        current_url = self.get_current_url()
        assert current_url.startswith(expected_url_part) or current_url.rstrip('/') == expected_url_part.rstrip('/'), \
               f"URL нового окна ({current_url}) не соответствует ожидаемому ({expected_url_part})"