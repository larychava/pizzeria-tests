import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.products_page import ProductsPage
from selenium.webdriver.common.action_chains import ActionChains

logger = logging.getLogger(__name__)


class DessertsPage(ProductsPage):
    CATEGORY_NAME = (By.CSS_SELECTOR, ".woocommerce-breadcrumb span")
    MAX_PRICE_INPUT = (By.ID, "max_price")
    FILTER_BUTTON = (By.CSS_SELECTOR, ".price_slider_amount button")
    PRODUCTS = (By.CSS_SELECTOR, "ul.products li.product")
    PRODUCT_PRICE = (
        By.CSS_SELECTOR,
        "li.product .price .woocommerce-Price-amount",
                     )
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "a.add_to_cart_button")
    PRODUCT_TITLE = (By.CSS_SELECTOR, "h3.collection_title")
    RIGHT_HANDLE = (
        By.CSS_SELECTOR,
        ".price_slider .ui-slider-handle:last-child",
                    )
    APPLY_BUTTON = (By.XPATH, "//button[normalize-space()='Применить']")

    def __init__(self, browser):
        self.browser = browser

    def is_desserts_page(self):
        logger.info("Проверяю, что открыта страница 'Десерты'")
        category = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.CATEGORY_NAME)
        ).text.strip()
        logger.debug(f"Название категории: {category}")
        return category == "Десерты"

    def set_max_price(self, price):
        logger.info(f"Устанавливаю максимальную цену: {price}")

        right_handle = WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(self.RIGHT_HANDLE)
        )

        self.browser.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            right_handle
        )

        actions = ActionChains(self.browser)
        actions.click_and_hold(right_handle)
        actions.move_by_offset(-240, 0)
        actions.release()
        actions.perform()

        logger.debug("Нажимаю кнопку 'Применить'")
        apply_btn = self.browser.find_element(*self.APPLY_BUTTON)
        apply_btn.click()

        logger.debug("Жду завершения AJAX-фильтрации")
        WebDriverWait(self.browser, 10).until(
            EC.invisibility_of_element_located((By.CSS_SELECTOR, ".blockUI"))
        )

        logger.debug("Жду обновления списка товаров")
        WebDriverWait(self.browser, 10).until(
            EC.presence_of_all_elements_located(self.PRODUCTS)
        )

    def all_products_price_lte(self, max_price):
        logger.info(f"Проверяю, что все товары ≤ {max_price} ₽")
        products = WebDriverWait(self.browser, 5).until(
            EC.presence_of_all_elements_located(self.PRODUCTS)
        )

        for product in products:
            price_text = product.find_element(*self.PRODUCT_PRICE).text
            logger.debug(f"Цена товара: {price_text}")

            cleaned = (
                price_text.replace("₽", "")
                .replace("руб.", "")
                .replace(" ", "")
                .replace("\u00A0", "")  # неразрывный пробел
                .replace(",", ".")
                .strip()
            )

            price = float(cleaned)
            logger.debug(f"Цена товара (число): {price}")

            if price > max_price:
                logger.info(f"Товар с ценой {price} превышает лимит")
                return False

        logger.info("Все товары соответствуют максимальной цене")
        return True

    def click_add_to_cart_button(self):
        logger.info("Добавляю товар в корзину")

        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON)
        )
        button.click()

        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "a.add_to_cart_button.added")
            )
        )

    def get_product_title(self):
        logger.info("Получаю название товара из карточки, связанной с кнопкой")

        button = WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(self.ADD_TO_CART_BUTTON)
        )

        product = button.find_element(By.XPATH, "./ancestor::li[contains(@class, 'product')]")

        title = product.find_element(By.CSS_SELECTOR, "h3").text

        logger.info(f"Название товара: {title}")
        return title.strip()

    def go_to_cart(self):
        logger.info("Перехожу в корзину")

        cart_link = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a.cart-contents.wcmenucart-contents"))
        )

        cart_link.click()

        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "form.woocommerce-cart-form"))
        )
