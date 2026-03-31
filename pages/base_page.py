from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging

logger = logging.getLogger(__name__)


class BasePage:
    MY_ACCOUNT_LINK = (By.XPATH, "//a[normalize-space()='Мой аккаунт']")

    def __init__(self, browser):
        self.browser = browser

    def find(self, locator):
        logger.debug(f"Ищу элемент: {locator}")
        return self.browser.find_element(*locator)

    def find_all(self, locator):
        logger.debug(f"Ищу все элементы: {locator}")
        return self.browser.find_elements(*locator)

    def go_to_my_account(self):
        logger.info("Переход на страницу 'Мой аккаунт'")
        link = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.MY_ACCOUNT_LINK)
        )
        link.click()
