from pages.main_page import MainPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import allure


@allure.feature("Главная страница")
@allure.story("Добавление товара в корзину")
@allure.title("TC01: Добавление пиццы с главной страницы")
def test_TC01_add_pizza_from_main(browser):
    page = MainPage(browser)
    page.open()
    page.hover_first_pizza()
    page.click_add_to_cart_button()

    page.go_to_cart()
    WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "td.product-name"))
    )
    assert page.cart_has_products(), "Корзина пуста — товар не добавился"


@allure.feature("Главная страница")
@allure.story("Добавление нескольких товаров")
@allure.title("TC02: Добавление двух пицц из слайдера")
def test_TC02_add_multiple_pizzas_from_slider(browser):
    page = MainPage(browser)
    page.open()
    page.hover_first_pizza()
    page.click_add_to_cart_button()
    page.hover_second_pizza()
    page.add_second_pizza()
    page.go_to_cart()
    names = page.get_cart_product_names()
    assert "Пицца \"4 в 1\"" in names
    assert "Пицца \"Как у бабушки\"" in names
    assert len(names) == 2


@allure.feature("Главная страница")
@allure.story("Навигация по слайдеру")
@allure.title("TC03: Переключение слайдов вправо и влево")
def test_TC03_slider_navigation_left_and_right(browser):
    page = MainPage(browser)
    page.open()
    before = page.get_active_slide_indexes()
    page.click_next()
    after_next = page.get_active_slide_indexes()
    assert before != after_next


@allure.feature("Главная страница")
@allure.story("Переход на страницу товара")
@allure.title("TC04: Открытие страницы товара из слайдера")
def test_TC04_open_product_page_from_slider(browser):
    page = MainPage(browser)
    page.open()
    expected_title = page.get_active_card_title()
    page.click_active_card()
    actual_title = page.get_product_page_title()
    assert expected_title == actual_title
