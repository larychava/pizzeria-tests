from pages.products_page import ProductsPage
from pages.cart_page import CartPage
import allure


@allure.feature("Страница товара")
@allure.story("Выбор борта пиццы")
@allure.title("TC05: Пользователь может выбрать сырный борт")
def test_TC05_choose_pizza_border(browser):
    browser.get("https://pizzeria.skillbox.cc/product/пицца-4-в-1/")
    page = ProductsPage(browser)

    page.select_cheese_border()
    assert page.get_selected_border() == "Сырный - 55.00 р."


@allure.feature("Страница товара")
@allure.story("Добавление пиццы с выбранным бортом в корзину")
@allure.title("TC06: Добавление пиццы с сырным бортом в корзину")
def test_TC06_add_pizza_with_border_to_cart(browser):
    browser.get("https://pizzeria.skillbox.cc/product/пицца-4-в-1/")
    page = ProductsPage(browser)

    page.select_cheese_border()
    page.add_to_cart()
    page.go_to_cart()
    cart = CartPage(browser)

    assert cart.get_border_option() == "Сырный борт"
