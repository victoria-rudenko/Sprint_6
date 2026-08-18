from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import TimeoutException
from selenium.common.exceptions import ElementClickInterceptedException


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def click_with_js_fallback(self, locator):
        element = self.find_element(locator)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    def send_keys_to_element(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def scroll_to_element(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def wait_for_page_load(self):
        self.wait.until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

    def wait_for_url_change(self, old_url):
        self.wait.until(lambda driver: driver.current_url != old_url)

    def get_current_url(self):
        return self.driver.current_url

    def switch_to_window(self, window_handle):
        self.driver.switch_to.window(window_handle)

    def get_window_handles(self):
        return self.driver.window_handles

    def wait_for_new_window(self, initial_handles_count):
        self.wait.until(lambda driver: len(driver.window_handles) > initial_handles_count)

    def wait_until_url_contains(self, url_part):
        try:
            self.wait.until(EC.url_contains(url_part))
        except TimeoutException:
            raise AssertionError(f"URL не содержит ожидаемую часть: {url_part}")

    def is_element_visible(self, locator):
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element is not None
        except TimeoutException:
            return False