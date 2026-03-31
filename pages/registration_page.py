import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)


class RegistrationPage:

    USERNAME_INPUT = (By.ID, "reg_username")
    EMAIL_INPUT = (By.ID, "reg_email")
    PASSWORD_INPUT = (By.ID, "reg_password")
    REGISTER_SUBMIT_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Зарегистрироваться' and @type='submit']"
    )
    SUCCESS_MESSAGE = (
        By.XPATH,
        "//div[normalize-space()='Регистрация завершена']"
    )

    def __init__(self, browser):
        self.browser = browser

    def enter_username(self, username):
        logger.info(f"Ввожу имя пользователя: {username}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        )
        logger.debug("Поле имени найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(username)

    def enter_email(self, email):
        logger.info(f"Ввожу email: {email}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.EMAIL_INPUT)
        )
        logger.debug("Поле email найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(email)

    def enter_password(self, password):
        logger.info("Ввожу пароль")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )
        logger.debug("Поле пароля найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(password)

    def click_submit_registration(self):
        logger.info("Отправляю форму регистрации")
        button = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.REGISTER_SUBMIT_BUTTON)
        )
        logger.debug("Кнопка регистрации кликабельна, нажимаю")
        button.click()

    def register_new_user(self, username, email, password):
        logger.info("Начинаю регистрацию нового пользователя")
        self.enter_username(username)
        self.enter_email(email)
        self.enter_password(password)
        self.click_submit_registration()

    def get_success_message_text(self):
        logger.debug("Ожидаю появления сообщения об успешной регистрации")
        element = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.SUCCESS_MESSAGE)
        )
        text = element.text
        logger.info(f"Сообщение об успехе: {text}")
        return text
