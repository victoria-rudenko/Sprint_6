from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys


class OrderPage:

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

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_first_button(self):
        button = self.driver.find_element(*self.first_order_button)
        button.click()

    def click_second_button(self):
        """
        Находит вторую кнопку 'Заказать', прокручивает страницу до неё,
        и затем кликает.
        """
        button = self.driver.find_element(*self.second_order_button)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        print("Прокрутили страницу до второй кнопки 'Заказать'.")
        clickable_button = self.wait.until(EC.element_to_be_clickable(self.second_order_button))
        clickable_button.click()

    def set_name(self, name):
        self.driver.find_element(*self.name).send_keys(name)

    def set_surname(self, surname):
        self.driver.find_element(*self.surname).send_keys(surname)

    def set_address(self, address):
        self.driver.find_element(*self.address).send_keys(address)

    def set_phone(self, phone):
        self.driver.find_element(*self.phone).send_keys(phone)

    def set_station(self, station_name):
        station_input_element = self.driver.find_element(*self.station_input)
        station_input_element.click()
        station_input_element.send_keys(station_name)
        station_input_element.send_keys(Keys.ARROW_DOWN)
        station_input_element.send_keys(Keys.ENTER)

    def click_next_button(self):
        next_button = self.driver.find_element(*self.next_button)
        next_button.click()

    def set_date(self, date_str):
        """
        Вводит дату и закрывает календарь, кликнув по телу страницы (body).
        """
        date_input_element = self.driver.find_element(*self.date)
        date_input_element.click()
        date_input_element.send_keys(date_str)
        body_element_obj = self.driver.find_element(*self.body_element)
        body_element_obj.click()
        print(f"Дата установлена: {date_str}, календарь закрыт кликом по body.")

    def set_duration(self, desired_duration_text='двое суток'):
        """
        Открывает dropdown "Срок аренды" и выбирает указанную опцию.
        Args:
            desired_duration_text (str): Текст опции, которую нужно выбрать. По умолчанию 'двое суток'.
        """
        dropdown_trigger = self.driver.find_element(*self.duration_dropdown_trigger)
        dropdown_trigger.click()
        self.wait.until(EC.visibility_of_element_located(self.duration_menu_container))
        option_locator = (By.XPATH, f"//div[@class='Dropdown-option' and text()='{desired_duration_text}']")
        try:
            option_element = self.wait.until(EC.element_to_be_clickable(option_locator))
            option_element.click()
        except Exception as e:
            raise

    def set_color(self):
        self.driver.find_element(*self.color).click()

    def set_comment(self, comment):
        self.driver.find_element(*self.comment).send_keys(comment)

    def click_final_order_button(self):
        final_order_button = self.driver.find_element(*self.final_order_button)
        final_order_button.click()

    def wait_for_page_load(self):
        self.wait.until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

    def click_confirm_yes_button(self):
        """
        Находит кнопку 'Да' во всплывающем окне и кликает по ней.
        """
        yes_button_element = self.wait.until(EC.element_to_be_clickable(self.confirm_yes_button))
        yes_button_element.click()

    def verify_order_confirmation_modal_is_visible(self):
        """
        Ожидает появления и проверяет видимость заголовка модального окна подтверждения заказа.
        Использует assert для проверки.
        """
        modal_header_element = self.wait.until(
            EC.visibility_of_element_located(self.order_confirmation_modal_header)
        )
        assert modal_header_element is not None, "Элемент заголовка модального окна не найден или не видим"

    def click_yandex_logo_and_verify_new_window(self):
        """
        Кликает по логотипу Яндекса и проверяет, что открывается новое окно с https://ya.ru/
        """
        yandex_img_element = self.driver.find_element(*self.yandex_logo)
        original_window_handles = set(self.driver.window_handles)
        yandex_img_element.click()
        try:
            self.wait.until(lambda driver: len(driver.window_handles) > len(original_window_handles))
        except TimeoutException:
            assert False, "Новое окно не открылось после клика по логотипу Яндекса."
        new_window_handles = set(self.driver.window_handles)
        new_window_handle = new_window_handles - original_window_handles
        assert len(new_window_handle) == 1, f"Ожидалось одно новое окно, найдено: {len(new_window_handle)}"
        new_window_handle = list(new_window_handle)[0]
        self.driver.switch_to.window(new_window_handle)
        expected_url_part = "https://ya.ru/"
        try:
            self.wait.until(EC.url_contains(expected_url_part))
        except TimeoutException:
            current_url_at_timeout = self.driver.current_url
            assert False, f"URL нового окна не стал '{expected_url_part}'. Был: '{current_url_at_timeout}'"
        assert self.driver.current_url.startswith(expected_url_part) or self.driver.current_url.rstrip(
            '/') == expected_url_part.rstrip('/'), \
            f"URL нового окна ({self.driver.current_url}) не соответствует ожидаемому ({expected_url_part})"
