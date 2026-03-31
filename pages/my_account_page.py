import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

logger = logging.getLogger(__name__)


class MyAccountPage:
    LOGGED_IN_USERNAME = (
        By.CSS_SELECTOR,
        ".woocommerce-MyAccount-content strong",
    )

    def __init__(self, browser):
        self.browser = browser

    def get_logged_in_username(self):
        logger.debug("Ожидаю отображение имени пользователя в личном кабинете")
        element = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.LOGGED_IN_USERNAME)
        )
        username = element.text
        logger.info(f"Имя залогиненного пользователя: {username}")
        return username
