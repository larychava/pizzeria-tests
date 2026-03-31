from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logger = logging.getLogger(__name__)


class AuthPage:
    REGISTER_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Зарегистрироваться']",
    )
    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[name='login']")

    def __init__(self, browser):
        self.browser = browser

    def click_register_button(self):
        logger.info("Нажимаю кнопку 'Зарегистрироваться'")
        button = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.REGISTER_BUTTON)
        )
        button.click()

    def enter_username(self, username):
        logger.info(f"Ввожу имя пользователя: {username}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.USERNAME_INPUT)
        )
        field.clear()
        field.send_keys(username)

    def enter_password(self, password):
        logger.info("Ввожу пароль")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.PASSWORD_INPUT)
        )
        field.clear()
        field.send_keys(password)

    def click_login_button(self):
        logger.info("Нажимаю кнопку 'Войти'")
        button = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        )
        button.click()

    def login(self, username, password):
        logger.info("Начинаю процесс авторизации")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
