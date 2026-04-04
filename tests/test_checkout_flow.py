import pytest
from pages.main_page import MainPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.base_page import BasePage
from pages.auth_page import AuthPage
from pages.registration_page import RegistrationPage
from pages.my_account_page import MyAccountPage
from datetime import date, timedelta
from pages.checkout_page import CheckoutPage
import time
import allure
import uuid


@allure.feature("Оформление заказа")
@allure.story("Требование авторизации и регистрация нового пользователя")
@allure.title("TC12: Для оформления заказа требуется регистрация")
def test_TC12_checkout_requires_auth_and_registration(browser):
    browser.get("https://pizzeria.skillbox.cc/product/пицца-4-в-1/")
    page = ProductsPage(browser)
    page.add_to_cart()
    page.go_to_cart()

    cart = CartPage(browser)
    cart.go_to_checkout()

    base = BasePage(browser)
    base.go_to_my_account()

    auth = AuthPage(browser)
    auth.click_register_button()

    registration = RegistrationPage(browser)
    uid = uuid.uuid4().hex[:4]
    username = f"u{uid}"
    email = f"{uid}@t.com"
    password = "Qwerty123!"

    registration.register_new_user(
        username=username,
        email=email,
        password=password
    )

    assert registration.get_success_message_text() == "Регистрация завершена"
    base.go_to_my_account()

    my_account = MyAccountPage(browser)
    assert my_account.get_logged_in_username() == username


@allure.feature("Оформление заказа")
@allure.story("Оформление заказа авторизованным пользователем")
@allure.title("TC13: Оформление заказа авторизованным пользователем")
@pytest.mark.xfail(reason="Баг: дата доставки не обновляется")
def test_TC13_checkout_as_authorized_user(authorized_user_with_cart):
    browser = authorized_user_with_cart
    cart = CartPage(browser)
    cart.go_to_checkout()
    checkout = CheckoutPage(browser)
    checkout.enter_first_name("Елена")
    checkout.enter_last_name("Иванова")
    checkout.enter_address("ул. Строительная, 5")
    checkout.enter_city("Москва")
    checkout.enter_state("Московская")
    checkout.enter_postcode("220000")
    checkout.enter_phone("+375291231231")
    checkout.select_delivery_date_tomorrow()
    checkout.select_payment_method_cod()
    checkout.accept_terms()
    checkout.place_order()
    assert checkout.get_generic_price() == "435,00₽"
    expected = (date.today() + timedelta(days=1)).strftime("%d.%m.%Y")
    assert checkout.get_order_date_text() == expected
    assert checkout.get_order_payment_method() == "Оплата при доставке"
    address = checkout.get_order_address_block()
    assert "Елена Иванова" in address
    assert "ул. Строительная, 5" in address
    assert "Москва" in address
    assert "Московская" in address
    assert "220000" in address
    assert checkout.get_order_phone() == "+375291231231"


@allure.feature("Промокоды")
@allure.story("Корректное применение купона")
@allure.title("TC14: Купон GIVEMEHALYAVA даёт скидку 10%")
def test_TC14_promocode_givemehalyava_10_percent_discount(
        authorized_user_with_cart,
):
    browser = authorized_user_with_cart
    cart = CartPage(browser)
    cart.go_to_checkout()
    checkout = CheckoutPage(browser)

    total_before = checkout.get_checkout_total_sum()
    checkout.apply_coupon("GIVEMEHALYAVA")
    total_after = checkout.get_checkout_total_sum()

    before = float(total_before.replace("₽", "").replace(",", "."))
    after = float(total_after.replace("₽", "").replace(",", "."))

    expected_after = round(before * 0.9, 2)

    assert after == expected_after


@allure.feature("Промокоды")
@allure.story("Обработка неверного купона")
@allure.title("TC15: Купон DC120 не даёт скидку и вызывает ошибку")
def test_TC15_promocode_DC120_no_discount_applied(authorized_user_with_cart):
    browser = authorized_user_with_cart
    cart = CartPage(browser)
    cart.go_to_checkout()
    checkout = CheckoutPage(browser)
    total_before = checkout.get_checkout_total_sum()
    error_text = checkout.apply_invalid_coupon("DC120")
    assert "Неверный купон" in error_text
    total_after = checkout.get_checkout_total_sum()
    before = float(total_before.replace("₽", "").replace(",", "."))
    after = float(total_after.replace("₽", "").replace(",", "."))
    assert after == before


@allure.feature("Промокоды")
@allure.story("Обработка серверной ошибки при применении купона")
@allure.title("TC16: Проверка суммы при серверной ошибке купона")
def test_TC16_promocode_GIVEMEHALYAVA_server_error_handling(
        authorized_user_with_cart,
):
    browser = authorized_user_with_cart

    def interceptor(request, response):
        if "apply_coupon" in request.url:
            response.status_code = 500
            response.headers["Content-Type"] = "text/plain"
            response.body = b""

    browser.response_interceptor = interceptor

    cart = CartPage(browser)
    cart.go_to_checkout()

    checkout = CheckoutPage(browser)
    total_before = checkout.get_checkout_total_sum()
    checkout.apply_coupon("GIVEMEHALYAVA", wait_for_ajax=False)
    time.sleep(2)
    total_after = checkout.get_checkout_total_sum()
    assert total_after == total_before
    assert checkout.get_applied_coupons_count() == 0
    assert not browser.find_elements(*CheckoutPage.COUPON_SUCCESS)
    assert not browser.find_elements(*CheckoutPage.COUPON_ERROR)


@allure.feature("Промокоды")
@allure.story("Одноразовое использование купона")
@allure.title("TC17: Купон GIVEMEHALYAVA можно применить только один раз")
@pytest.mark.xfail(reason="Баг: купон применяется повторно, сумма меняется")
def test_TC17_promocode_GIVEMEHALYAVA_one_time_usage(
        authorized_user_with_cart,
):
    browser = authorized_user_with_cart
    cart = CartPage(browser)
    cart.go_to_checkout()
    checkout = CheckoutPage(browser)
    checkout.apply_coupon("GIVEMEHALYAVA")
    checkout.accept_terms()
    checkout.place_order()
    checkout.wait_order_page_to_finish()
    main = MainPage(browser)
    main.go_to_main_page()
    main.hover_first_pizza()
    main.click_add_to_cart_button()

    cart = CartPage(browser)
    cart.go_to_checkout()

    checkout = CheckoutPage(browser)
    total_before_second_try = checkout.get_checkout_total_sum()
    checkout.apply_coupon("GIVEMEHALYAVA")
    total_after_second_try = checkout.get_checkout_total_sum()
    assert total_after_second_try == total_before_second_try
    assert checkout.get_applied_coupons_count() == 0
