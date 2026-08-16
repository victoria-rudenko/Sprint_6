import pytest
from pages.faq_page import FAQPage


class TestFAQAnswers:

    @pytest.mark.parametrize("question_num, expected_text", [
        (0, "Сутки — 400 рублей. Оплата курьеру — наличными или картой."),
        (1,
         "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."),
        (2,
         "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."),
        (3, "Только начиная с завтрашнего дня. Но скоро станем расторопнее."),
        (4, "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."),
        (5,
         "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."),
        (6, "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."),
        (7, "Да, обязательно. Всем самокатов! И Москве, и Московской области."),
    ])
    def test_answer(self, driver, question_num, expected_text):
        driver.get('https://qa-scooter.education-services.ru/')
        faq_page = FAQPage(driver)

        faq_page.wait_for_page_load()

        # Клик на нужный вопрос
        click_method_name = f"click_question_{question_num}"
        click_method = getattr(faq_page, click_method_name)
        click_method()

        # Ждем, пока ответ станет видимым
        faq_page.wait_for_load_answer(question_num)

        # Получаем текст ответа
        actual_text = faq_page.get_answer_text(question_num)
        assert actual_text == expected_text, f"Для вопроса {question_num} ожидался ответ: '{expected_text}', но получен: '{actual_text}'"
