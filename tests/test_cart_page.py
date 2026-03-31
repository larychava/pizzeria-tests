from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.desserts_page import DessertsPage
import allure


@allure.feature("Корзина")
@allure.story("Отображение выбранных опций товара")
@allure.title("TC07: Корзина содержит пиццу с выбранным сырным бортом")
def test_TC07_cart_contains_pizza_with_selected_border(browser):
    browser.get("https://pizzeria.skillbox.cc/product/пицца-4-в-1/")
    page = ProductsPage(browser)
    page.select_cheese_border()
    page.add_to_cart()
    page.go_to_cart()
    cart = CartPage(browser)
    assert cart.get_product_name() == 'Пицца "4 в 1"'
    assert cart.get_border_option() == "Сырный борт"
    assert cart.get_quantity() == "1"


@allure.feature("Корзина")
@allure.story("Изменение количества товара")
@allure.title("TC08: Корзина обновляет количество после увеличения")
def test_TC08_cart_updates_quantity_after_increase(browser):
    browser.get("https://pizzeria.skillbox.cc/product/пицца-4-в-1/")
    product = ProductsPage(browser)
    product.select_cheese_border()
    product.add_to_cart()
    product.go_to_cart()

    cart = CartPage(browser)
    cart.increase_quantity()
    cart.update_cart()
    assert cart.get_quantity() == "2"


@allure.feature("Корзина")
@allure.story("Удаление товара")
@allure.title("TC09: Пользователь может удалить пиццу из корзины")
def test_TC09_remove_pizza_from_cart(browser):
    browser.get("https://pizzeria.skillbox.cc/product/пицца-4-в-1/")
    product = ProductsPage(browser)
    product.select_cheese_border()
    product.add_to_cart()
    product.go_to_cart()

    cart = CartPage(browser)
    cart.remove_item()
    assert cart.is_cart_empty()


@allure.feature("Корзина")
@allure.story("Навигация по меню из корзины")
@allure.title("TC10: Переход в раздел десертов из корзины")
def test_TC10_go_to_menu_for_desserts_from_cart(browser):
    browser.get("https://pizzeria.skillbox.cc/product/пицца-4-в-1/")
    product = ProductsPage(browser)
    product.select_cheese_border()
    product.add_to_cart()
    product.go_to_cart()

    cart = CartPage(browser)
    cart.hover_menu()
    cart.wait_for_desserts_visible()
    cart.click_desserts()
    desserts = DessertsPage(browser)
    assert desserts.is_desserts_page()
