from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
from .base_page import BasePage
import allure


class FAQPage(BasePage):

    question_0 = [By.ID, "accordion__heading-0"]
    question_1 = [By.ID, "accordion__heading-1"]
    question_2 = [By.ID, "accordion__heading-2"]
    question_3 = [By.ID, "accordion__heading-3"]
    question_4 = [By.ID, "accordion__heading-4"]
    question_5 = [By.ID, "accordion__heading-5"]
    question_6 = [By.ID, "accordion__heading-6"]
    question_7 = [By.ID, "accordion__heading-7"]

    answer_0 = [By.ID, "accordion__panel-0"]
    answer_1 = [By.ID, "accordion__panel-1"]
    answer_2 = [By.ID, "accordion__panel-2"]
    answer_3 = [By.ID, "accordion__panel-3"]
    answer_4 = [By.ID, "accordion__panel-4"]
    answer_5 = [By.ID, "accordion__panel-5"]
    answer_6 = [By.ID, "accordion__panel-6"]
    answer_7 = [By.ID, "accordion__panel-7"]

    @allure.step("Кликаем на вопрос №{num}")
    def _click_question_by_num(self, num):
        locator = getattr(self, f"question_{num}")
        # Прокручиваем к элементу перед кликом
        self.scroll_to_element(locator)
        element = self.find_element(locator)
        try:
            # Пробуем обычный клик
            element.click()
        except ElementClickInterceptedException:
            # Если обычный клик не сработал, используем JS
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Клик на первый вопрос")
    def click_question_0(self): self._click_question_by_num(0)

    @allure.step("Клик на второй вопрос")
    def click_question_1(self): self._click_question_by_num(1)

    @allure.step("Клик на третий вопрос")
    def click_question_2(self): self._click_question_by_num(2)

    @allure.step("Клик на четвёртый вопрос")
    def click_question_3(self): self._click_question_by_num(3)

    @allure.step("Клик на пятый вопрос")
    def click_question_4(self): self._click_question_by_num(4)

    @allure.step("Клик на шестой вопрос")
    def click_question_5(self): self._click_question_by_num(5)

    @allure.step("Клик на седьмой вопрос")
    def click_question_6(self): self._click_question_by_num(6)

    @allure.step("Клик на восьмой вопрос")
    def click_question_7(self): self._click_question_by_num(7)

    @allure.step("Ожидаем появление ответа на вопрос №{num}")
    def wait_for_load_answer(self, num):
        locator = (By.ID, f"accordion__panel-{num}")
        self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Получаем текст ответа на вопрос №{num}")
    def get_answer_text(self, num):
        locator = getattr(self, f"answer_{num}")
        element = self.find_element(locator)
        return element.text