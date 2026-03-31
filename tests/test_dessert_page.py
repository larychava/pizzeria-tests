from pages.desserts_page import DessertsPage
from pages.cart_page import CartPage
import allure


@allure.feature("Страница десертов")
@allure.story("Фильтрация по цене и добавление товара в корзину")
@allure.title("TC11: Фильтрация десертов по цене и добавление в корзину")
def test_TC11_filter_desserts_by_price_and_add_to_cart(browser):
    browser.get("https://pizzeria.skillbox.cc/product-category/menu/deserts/")
    desserts = DessertsPage(browser)
    desserts.set_max_price(130)
    assert desserts.all_products_price_lte(130)
    desserts.click_add_to_cart_button()
    product_name = desserts.get_product_title()
    desserts.go_to_cart()
    cart = CartPage(browser)
    assert cart.product_is_in_cart(product_name)
