from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class FAQPage:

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

    def __init__(self, driver):
        self.driver = driver

    def _click_question_by_num(self, num):
        locator = getattr(self, f"question_{num}")
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.execute_script("arguments[0].click();", element)

    def click_question_0(self): self._click_question_by_num(0)
    def click_question_1(self): self._click_question_by_num(1)
    def click_question_2(self): self._click_question_by_num(2)
    def click_question_3(self): self._click_question_by_num(3)
    def click_question_4(self): self._click_question_by_num(4)
    def click_question_5(self): self._click_question_by_num(5)
    def click_question_6(self): self._click_question_by_num(6)
    def click_question_7(self): self._click_question_by_num(7)

    def wait_for_page_load(self):
        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )

    def wait_for_load_answer(self, num):
        locator = (By.ID, f"accordion__panel-{num}")
        WebDriverWait(self.driver, 3).until(EC.visibility_of_element_located(locator))

    def get_answer_text(self, num):
        locator = getattr(self, f"answer_{num}")
        element = self.driver.find_element(*locator)
        return element.text