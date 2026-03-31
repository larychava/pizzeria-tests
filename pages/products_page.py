import logging
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


logger = logging.getLogger(__name__)


class ProductsPage(BasePage):

    BORDER_SELECT = (By.CSS_SELECTOR, 'select[name="board_pack"]')
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "button.single_add_to_cart_button")
    CART_LINK = (By.CSS_SELECTOR, 'li#menu-item-29 a')

    def __init__(self, browser):
        self.browser = browser

    def add_to_cart_by_id(self, product_id):
        logger.debug(f"Формирую локатор для товара ID {product_id}")
        return (
            By.CSS_SELECTOR,
            f"a.add_to_cart_button[data-product_id='{product_id}']",
        )

    def select_cheese_border(self):
        logger.info("Выбираю бортик: Сырный")
        select = Select(self.browser.find_element(*self.BORDER_SELECT))
        logger.debug("Поле выбора бортика найдено, выбираю нужный вариант")
        select.select_by_visible_text("Сырный - 55.00 р.")

    def get_selected_border(self):
        logger.debug("Получаю выбранный бортик")
        select = Select(self.browser.find_element(*self.BORDER_SELECT))
        value = select.first_selected_option.text
        logger.info(f"Выбранный бортик: {value}")
        return value

    def add_to_cart(self):
        logger.info("Добавляю товар в корзину")
        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON)
        )
        logger.debug("Кнопка 'Добавить в корзину' кликабельна, нажимаю")
        button.click()

    def go_to_cart(self):
        logger.info("Перехожу в корзину")
        self.browser.find_element(*self.CART_LINK).click()

    def add_product_by_id(self, product_id):
        logger.info(f"Добавляю товар с ID {product_id} в корзину")
        locator = self.add_to_cart_by_id(product_id)
        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(locator)
        )
        logger.debug(f"Кнопка для товара {product_id} кликабельна, нажимаю")
        button.click()
