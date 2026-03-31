from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logger = logging.getLogger(__name__)


class BonusProgramPage:
    BONUS_USERNAME = (By.ID, "bonus_username")
    BONUS_PHONE = (By.ID, "bonus_phone")
    BONUS_SUBMIT = (By.NAME, "bonus")
    BONUS_SUCCESS_MESSAGE = (
        By.XPATH,
        "//h3[contains(text(), 'Ваша карта оформлена')]",
    )
    NAME_ERROR = (
        By.XPATH,
        "//div[@id='bonus_content' and contains(text(), 'Имя')]",
    )
    PHONE_ERROR = (By.ID, "bonus_content")

    def __init__(self, browser):
        self.browser = browser

    def enter_bonus_username(self, name):
        logger.info(f"Ввожу имя для бонусной программы: {name}")
        field = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(self.BONUS_USERNAME)
        )
        logger.debug("Поле имени найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(name)

    def enter_bonus_phone(self, phone):
        logger.info(f"Ввожу номер телефона для бонусной программы: {phone}")
        field = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(self.BONUS_PHONE)
        )
        logger.debug("Поле телефона найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(phone)

    def submit_bonus_form(self):
        logger.info("Отправляю форму бонусной программы")
        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(self.BONUS_SUBMIT)
        )
        logger.debug("Кнопка отправки формы найдена, кликаю")
        button.click()

    def is_bonus_card_successfully_created(self):
        logger.info("Проверяю успешное оформление бонусной карты")
        return WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(self.BONUS_SUCCESS_MESSAGE)
        )

    def is_name_error_displayed(self):
        logger.info("Проверяю отображение ошибки имени")
        return WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(self.NAME_ERROR)
        )

    def is_phone_error_displayed(self):
        logger.info("Проверяю отображение ошибки телефона")
        return WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.PHONE_ERROR)
        )
