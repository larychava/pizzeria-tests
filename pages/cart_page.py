import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

logger = logging.getLogger(__name__)


class CartPage:
    CART_ITEM = (By.CSS_SELECTOR, "tr.cart_item")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".product-name a")
    BORDER_OPTION = (By.CSS_SELECTOR, ".variation dd p")
    QUANTITY_INPUT = (By.CSS_SELECTOR, 'input.qty')
    UPDATE_BUTTON = (By.NAME, 'update_cart')
    REMOVE_BUTTON = (By.CSS_SELECTOR, "a.remove")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, "p.cart-empty")
    MENU = (By.CSS_SELECTOR, "#menu-item-389")
    DESSERTS = (By.CSS_SELECTOR, "#menu-item-391 > a")
    CHECKOUT_MENU_LINK = (
        By.XPATH,
        "//a[normalize-space()='Оформление заказа']",
    )

    def __init__(self, browser):
        self.browser = browser

    def get_border_option(self):
        logger.debug("Получаю выбранную опцию бортика")
        item = self.browser.find_element(*self.CART_ITEM)
        value = item.find_element(*self.BORDER_OPTION).text
        logger.info(f"Опция бортика: {value}")
        return value

    def get_product_name(self):
        logger.debug("Получаю название товара из корзины")
        name = self.browser.find_element(*self.PRODUCT_NAME).text
        logger.info(f"Название товара: {name}")
        return name

    def get_quantity(self):
        logger.debug("Получаю количество товара в корзине")
        element = self.browser.find_element(*self.QUANTITY_INPUT)
        qty = element.get_attribute("value")
        logger.info(f"Текущее количество товара: {qty}")
        return qty

    def increase_quantity(self):
        logger.info("Увеличиваю количество товара до 2")
        qty = self.browser.find_element(*self.QUANTITY_INPUT)
        logger.debug("Очищаю поле количества и ввожу новое значение")
        qty.clear()
        qty.send_keys("2")

    def update_cart(self):
        logger.info("Обновляю корзину")
        self.browser.find_element(*self.UPDATE_BUTTON).click()

    def remove_item(self):
        logger.info("Удаляю товар из корзины")
        self.browser.find_element(*self.REMOVE_BUTTON).click()

    def is_cart_empty(self):
        logger.info("Проверяю, пуста ли корзина")
        try:
            WebDriverWait(self.browser, 5).until(
                EC.visibility_of_element_located(self.EMPTY_CART_MESSAGE)
            )
            logger.info("Корзина пуста")
            return True
        except Exception:
            logger.debug("Сообщение о пустой корзине не найдено")
            return False

    def hover_menu(self):
        logger.info("Навожу курсор на меню")
        menu = self.browser.find_element(*self.MENU)
        ActionChains(self.browser).move_to_element(menu).perform()

    def wait_for_desserts_visible(self):
        logger.debug("Ожидаю появления пункта 'Десерты'")
        WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.DESSERTS)
        )

    def click_desserts(self):
        logger.info("Перехожу в категорию 'Десерты'")
        WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.DESSERTS)
        ).click()

    def product_is_in_cart(self, product_name):
        logger.info(f"Проверяю, что товар '{product_name}' есть в корзине")
        items = WebDriverWait(self.browser, 5).until(
            EC.presence_of_all_elements_located(self.PRODUCT_NAME)
        )
        result = any(product_name in item.text for item in items)
        logger.info(f"Результат проверки: {result}")
        return result

    def go_to_checkout(self):
        logger.info("Перехожу на страницу 'Оформление заказа'")
        link = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.CHECKOUT_MENU_LINK)
        )
        link.click()
