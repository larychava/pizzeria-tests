import logging
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class MainPage(BasePage):
    URL = "https://pizzeria.skillbox.cc/"

    MENU_BUTTON = (By.CSS_SELECTOR, "a[href*='product-category/menu']")
    CART_BUTTON = (By.CSS_SELECTOR, "a[href*='cart']")
    ACCOUNT_BUTTON = (By.CSS_SELECTOR, "a[href*='my-account']")
    BONUS_PROGRAM_BUTTON = (By.CSS_SELECTOR, "a[href*='/bonus/']")
    PIZZA_BUTTON = (By.CSS_SELECTOR, "a[href*='product-category/menu/pizza']")

    ACTIVE_CARD = (By.CSS_SELECTOR, "li.slick-active")
    ACTIVE_CARD_IMG = (By.CSS_SELECTOR, "li.slick-active .item-img")
    ACTIVE_ADD_BUTTON = (
        By.CSS_SELECTOR,
        "li.slick-active a.add_to_cart_button",
    )
    ACTIVE_ADD_BUTTON_ADDED = (
        By.CSS_SELECTOR,
        "li.slick-active a.add_to_cart_button.added",
    )
    SECOND_PIZZA_IMG = (By.CSS_SELECTOR, "li.slick-active .item-img img")
    SECOND_PIZZA_ADD = (
        By.CSS_SELECTOR,
        "li.slick-active a.add_to_cart_button[data-product_id='423']"
    )
    ACTIVE_SLIDE = (
        By.CSS_SELECTOR,
        "li.slick-slide.slick-active:not(.slick-cloned)",
    )
    SLIDER_NEXT = (By.CSS_SELECTOR, ".slick-next")
    SLIDER_PREV = (By.CSS_SELECTOR, ".slick-prev")
    ACTIVE_CARD_LINK = (By.CSS_SELECTOR, "li.slick-active .item-img a")
    PRODUCT_TITLE = (By.CSS_SELECTOR, "h1.product_title")
    ORDER_BLOCK = (By.CSS_SELECTOR, ".woocommerce-order")
    ADD_TO_CART_423 = (
        By.CSS_SELECTOR,
        "li.slick-active a.add_to_cart_button.added[data-product_id='423']",
    )
    CART_PRODUCT_NAME = (By.CSS_SELECTOR, "td.product-name")
    CART_LINK = (By.CSS_SELECTOR, 'li#menu-item-29 a')
    PIZZA_CARDS = (By.CSS_SELECTOR, "li.slick-active .item-img")

    def __init__(self, browser):
        self.browser = browser

    def open(self):
        logger.info("Открываю главную страницу")
        self.browser.get(self.URL)

    def go_to_menu(self):
        logger.info("Перехожу в раздел 'Меню'")
        logger.debug("Ожидаю завершения загрузки страницы заказа")
        WebDriverWait(self.browser, 10).until_not(
            EC.presence_of_element_located(self.ORDER_BLOCK)
        )

        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(self.MENU_BUTTON)
        )
        logger.debug("Кликаю по кнопке 'Меню' через JS")
        self.browser.execute_script("arguments[0].click();", button)

    def go_to_account(self):
        logger.info("Перехожу в личный кабинет")
        self.browser.find_element(*self.ACCOUNT_BUTTON).click()

    def go_to_bonus(self):
        logger.info("Перехожу в бонусную программу")
        self.browser.find_element(*self.BONUS_BUTTON).click()

    def hover_first_pizza(self):
        logger.info("Навожу курсор на первую пиццу")
        card = self.browser.find_element(*self.ACTIVE_CARD_IMG)
        ActionChains(self.browser).move_to_element(card).perform()

    def click_add_to_cart_button(self):
        logger.info("Добавляю активную пиццу в корзину")
        btn = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(self.ACTIVE_ADD_BUTTON)
        )
        btn.click()
        logger.debug("Ожидаю, когда кнопка сменит состояние на 'added'")
        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(self.ACTIVE_ADD_BUTTON_ADDED)
        )

    def go_to_cart(self):
        logger.info("Перехожу в корзину")
        self.browser.find_element(*self.CART_LINK).click()

    def cart_has_products(self):
        logger.debug("Проверяю, есть ли товары в корзине")
        products = self.browser.find_elements(*self.CART_PRODUCT_NAME)
        result = len(products) > 0
        logger.info(f"Товары в корзине: {result}")
        return result

    def hover_second_pizza(self):
        logger.info("Навожу курсор на вторую пиццу")
        card = self.browser.find_elements(*self.PIZZA_CARDS)[1]
        ActionChains(self.browser).move_to_element(card).perform()

    def add_second_pizza(self):
        logger.info("Добавляю вторую пиццу в корзину")
        btn = WebDriverWait(self.browser, 15).until(
            EC.element_to_be_clickable(self.SECOND_PIZZA_ADD)
        )
        btn.click()
        logger.debug("Ожидаю подтверждение добавления второй пиццы")
        WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located(self.ADD_TO_CART_423)
        )

    def get_cart_product_names(self):
        logger.debug("Получаю список товаров в корзине")
        elements = self.browser.find_elements(*self.CART_PRODUCT_NAME)
        names = [el.text for el in elements]
        logger.info(f"Товары в корзине: {names}")
        return names

    def get_active_slide_indexes(self):
        logger.debug("Получаю индексы активных слайдов")
        active = self.browser.find_elements(
            By.CSS_SELECTOR,
            "li.slick-slide.slick-active"
        )
        indexes = [int(el.get_attribute("data-slick-index")) for el in active]
        logger.info(f"Активные слайды: {indexes}")
        return indexes

    def click_next(self):
        logger.info("Переключаю слайдер вперёд")
        self.hover_slider()
        WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(self.SLIDER_NEXT)
        ).click()

    def hover_slider(self):
        logger.debug("Навожу курсор на слайдер")
        container = self.browser.find_element(
            By.CSS_SELECTOR,
            ".new-prod-slide.slick-slider",
        )
        ActionChains(self.browser).move_to_element(container).perform()

    def click_active_card(self):
        logger.info("Открываю активную карточку товара")
        self.browser.find_element(*self.ACTIVE_CARD_LINK).click()

    def get_active_card_title(self):
        logger.debug("Получаю название активной карточки")
        title = self.browser.find_element(
            *self.ACTIVE_CARD_LINK
        ).get_attribute("title")
        logger.info(f"Название активной карточки: {title}")
        return title

    def get_product_page_title(self):
        logger.debug("Получаю заголовок страницы товара")
        title = self.browser.find_element(*self.PRODUCT_TITLE).text.strip()
        logger.info(f"Заголовок страницы товара: {title}")
        return title

    def go_to_pizza(self):
        logger.info("Перехожу в категорию 'Пицца'")
        menu = self.find(self.MENU_BUTTON)
        pizza = self.find(self.PIZZA_BUTTON)

        ActionChains(self.browser).move_to_element(menu).perform()

        WebDriverWait(self.browser, 5).until(
            EC.visibility_of(pizza)
        )

        pizza.click()

    def go_to_bonus_program(self):
        logger.info("Перехожу в бонусную программу")
        button = WebDriverWait(self.browser, 10).until(
            EC.element_to_be_clickable(self.BONUS_PROGRAM_BUTTON)
        )
        button.click()

    def go_to_main_page(self):
        logger.info("Возвращаюсь на главную страницу")
        self.browser.get("http://pizzeria.skillbox.cc/")
