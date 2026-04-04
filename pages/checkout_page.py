import logging
from datetime import date, timedelta
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

logger = logging.getLogger(__name__)


class CheckoutPage:
    FIRST_NAME_INPUT = (By.ID, "billing_first_name")
    LAST_NAME_INPUT = (By.ID, "billing_last_name")
    ADDRESS_INPUT = (By.ID, "billing_address_1")
    CITY_INPUT = (By.ID, "billing_city")
    STATE_INPUT = (By.ID, "billing_state")
    POSTCODE_INPUT = (By.ID, "billing_postcode")
    PHONE_INPUT = (By.ID, "billing_phone")
    ORDER_DATE_INPUT = (By.ID, "order_date")
    PAYMENT_COD = (By.ID, "payment_method_cod")
    TERMS_CHECKBOX = (By.ID, "terms")
    PLACE_ORDER_BUTTON = (By.ID, "place_order")
    GENERIC_PRICE = (By.CSS_SELECTOR, ".woocommerce-Price-amount.amount")
    ORDER_DATE_TEXT = (
        By.CSS_SELECTOR,
        ".woocommerce-order-overview__date strong",
    )
    ORDER_PAYMENT_METHOD = (
        By.CSS_SELECTOR,
        ".woocommerce-order-overview__payment-method strong",
    )
    ORDER_ADDRESS_BLOCK = (By.CSS_SELECTOR, "address")
    ORDER_PHONE = (By.CSS_SELECTOR, ".woocommerce-customer-details--phone")
    SHOW_COUPON_LINK = (By.CSS_SELECTOR, "a.showcoupon")
    CHECKOUT_TOTAL_SUM = (
        By.CSS_SELECTOR,
        "tr.order-total .woocommerce-Price-amount.amount",
    )
    COUPON_INPUT = (By.ID, "coupon_code")
    APPLY_COUPON_BUTTON = (By.CSS_SELECTOR, "button[name='apply_coupon']")
    COUPON_SUCCESS = (By.CSS_SELECTOR, "div.woocommerce-message")
    COUPON_ERROR = (By.CSS_SELECTOR, "ul.woocommerce-error li")
    COUPON_ROWS = (By.CSS_SELECTOR, "tr.cart-discount")
    ORDER_BLOCK = (By.CSS_SELECTOR, ".woocommerce-order")

    def __init__(self, browser):
        self.browser = browser

    def enter_first_name(self, first_name):
        logger.info(f"Ввожу имя: {first_name}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.FIRST_NAME_INPUT)
        )
        logger.debug("Поле имени найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(first_name)

    def enter_last_name(self, last_name):
        logger.info(f"Ввожу фамилию: {last_name}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.LAST_NAME_INPUT)
        )
        logger.debug("Поле фамилии найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(last_name)

    def enter_address(self, address):
        logger.info(f"Ввожу адрес: {address}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.ADDRESS_INPUT)
        )
        logger.debug("Поле адреса найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(address)

    def enter_city(self, city):
        logger.info(f"Ввожу город: {city}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.CITY_INPUT)
        )
        logger.debug("Поле города найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(city)

    def enter_state(self, state):
        logger.info(f"Ввожу область/регион: {state}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.STATE_INPUT)
        )
        logger.debug("Поле региона найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(state)

    def enter_postcode(self, postcode):
        logger.info(f"Ввожу почтовый индекс: {postcode}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.POSTCODE_INPUT)
        )
        logger.debug("Поле индекса найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(postcode)

    def enter_phone(self, phone):
        logger.info(f"Ввожу номер телефона: {phone}")
        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.PHONE_INPUT)
        )
        logger.debug("Поле телефона найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(phone)

    def select_delivery_date_tomorrow(self):
        tomorrow = date.today() + timedelta(days=1)
        formatted = tomorrow.strftime("%d.%m.%Y")
        logger.info(f"Выбираю дату доставки: {formatted}")

        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.ORDER_DATE_INPUT)
        )
        logger.debug("Поле даты найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(formatted)

    def select_payment_method_cod(self):
        logger.info("Выбираю способ оплаты: Оплата при доставке")
        radio = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.PAYMENT_COD)
        )
        radio.click()

    def accept_terms(self):
        logger.info("Принимаю условия использования")
        checkbox = WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located((By.ID, "terms"))
        )
        logger.debug("Скроллю к чекбоксу условий")
        self.browser.execute_script(
            "arguments[0].scrollIntoView(true);",
            checkbox,
        )
        checkbox.click()

    def place_order(self):
        logger.info("Оформляю заказ")
        button = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.PLACE_ORDER_BUTTON)
        )
        button.click()

    def get_generic_price(self):
        logger.info("Оформляю заказ")
        element = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.GENERIC_PRICE)
        )
        price = element.text
        logger.info(f"Цена товара: {price}")
        return price

    def get_order_date_text(self):
        logger.debug("Получаю дату заказа")
        element = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.ORDER_DATE_TEXT)
        )
        value = element.text
        logger.info(f"Дата заказа: {value}")
        return value

    def get_order_payment_method(self):
        logger.debug("Получаю способ оплаты из заказа")
        element = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.ORDER_PAYMENT_METHOD)
        )
        value = element.text
        logger.info(f"Способ оплаты: {value}")
        return value

    def get_order_address_block(self):
        logger.debug("Получаю адрес доставки из заказа")
        element = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.ORDER_ADDRESS_BLOCK)
        )
        value = element.text
        logger.info(f"Адрес доставки: {value}")
        return value

    def get_order_phone(self):
        logger.debug("Получаю телефон из заказа")
        element = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.ORDER_PHONE)
        )
        value = element.text
        logger.info(f"Телефон в заказе: {value}")
        return value

    def get_checkout_total_sum(self):
        logger.debug("Получаю итоговую сумму заказа")
        element = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.CHECKOUT_TOTAL_SUM)
        )
        value = element.text
        logger.info(f"Итоговая сумма: {value}")
        return value

    def open_coupon_field(self):
        logger.info("Открываю поле для ввода купона")
        link = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.SHOW_COUPON_LINK)
        )
        link.click()

    def apply_coupon(self, code, wait_for_ajax=True):
        logger.info(f"Применяю купон: {code}")
        self.open_coupon_field()

        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.COUPON_INPUT)
        )
        logger.debug("Поле купона найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(code)

        button = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.APPLY_COUPON_BUTTON)
        )
        logger.debug("Кликаю по кнопке применения купона через JS")
        self.browser.execute_script("arguments[0].click();", button)

        if wait_for_ajax:
            try:
                WebDriverWait(self.browser, 10).until(
                    EC.visibility_of_element_located(self.COUPON_SUCCESS)
                )
            except TimeoutException:

                WebDriverWait(self.browser, 5).until_not(
                    EC.presence_of_element_located(self.COUPON_ROWS))

    def get_coupon_error_text(self):
        logger.debug("Получаю текст ошибки купона")
        element = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.COUPON_ERROR)
        )
        value = element.text
        logger.info(f"Ошибка купона: {value}")
        return value

    def apply_invalid_coupon(self, code):
        logger.info(f"Пробую применить неверный купон: {code}")
        self.open_coupon_field()

        field = WebDriverWait(self.browser, 5).until(
            EC.visibility_of_element_located(self.COUPON_INPUT)
        )
        logger.debug("Поле купона найдено, очищаю и ввожу значение")
        field.clear()
        field.send_keys(code)

        button = WebDriverWait(self.browser, 5).until(
            EC.element_to_be_clickable(self.APPLY_COUPON_BUTTON)
        )
        logger.debug("Кликаю по кнопке применения купона через JS")
        self.browser.execute_script("arguments[0].click();", button)

        error = WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(self.COUPON_ERROR)
        )
        logger.info(f"Ошибка при применении купона: {error.text}")
        return error.text

    def get_applied_coupons_count(self):
        logger.debug("Получаю количество применённых купонов")
        count = len(self.browser.find_elements(*self.COUPON_ROWS))
        logger.info(f"Количество применённых купонов: {count}")
        return count

    def wait_order_page_to_finish(self):
        logger.debug("Ожидаю завершения загрузки страницы заказа")
        WebDriverWait(self.browser, 20).until_not(
            EC.presence_of_element_located(self.ORDER_BLOCK)
        )
