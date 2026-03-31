from pages.main_page import MainPage
from pages.base_page import BasePage
from pages.auth_page import AuthPage
from pages.bonus_page import BonusProgramPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure


@allure.feature("Бонусная программа")
@allure.story("Успешная активация")
@allure.title("TC18: Успешная активация бонусной карты")
def test_TC18_successful_bonus_program_activation(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.enter_bonus_username("Елена")
    bonus.enter_bonus_phone("+7900123456")
    bonus.submit_bonus_form()
    alert = WebDriverWait(browser, 5).until(EC.alert_is_present())
    alert.accept()
    assert bonus.is_bonus_card_successfully_created()


@allure.feature("Бонусная программа")
@allure.story("Валидация имени")
@allure.title("TC19: Ошибка при пустом имени")
def test_TC19_bonus_program_empty_name_validation(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.enter_bonus_phone("+7900123456")
    bonus.submit_bonus_form()
    assert bonus.is_name_error_displayed()


@allure.feature("Бонусная программа")
@allure.story("Валидация имени")
@allure.title("TC20: Ошибка при вводе имени из цифр")
def test_TC20_bonus_program_name_digits_validation(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.enter_bonus_username("12345")
    bonus.enter_bonus_phone("+7900123456")
    bonus.submit_bonus_form()
    assert bonus.is_name_error_displayed()


@allure.feature("Бонусная программа")
@allure.story("Валидация имени")
@allure.title("TC21: Ошибка при вводе имени со спецсимволами")
def test_TC21_bonus_program_name_special_chars_validation(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.enter_bonus_username("@#$%")
    bonus.enter_bonus_phone("+7900123456")
    bonus.submit_bonus_form()
    assert bonus.is_name_error_displayed()


@allure.feature("Бонусная программа")
@allure.story("Валидация имени")
@allure.title("TC22: Ошибка при слишком длинном имени")
def test_TC22_bonus_program_name_length_validation(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    long_name = "A" * 150

    bonus.enter_bonus_username(long_name)
    bonus.enter_bonus_phone("+7900123456")
    bonus.submit_bonus_form()
    assert bonus.is_name_error_displayed()


@allure.feature("Бонусная программа")
@allure.story("Валидация телефона")
@allure.title("TC23: Ошибка при пустом телефоне")
def test_TC23_bonus_program_phone_empty_validation(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.enter_bonus_username("Елена")
    bonus.submit_bonus_form()
    assert bonus.is_phone_error_displayed()


@allure.feature("Бонусная программа")
@allure.story("Валидация телефона")
@allure.title("TC24: Ошибка при вводе телефона с буквами")
def test_TC24_bonus_program_phone_letters_validation(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.enter_bonus_username("Елена")
    bonus.enter_bonus_phone("abcde")
    bonus.submit_bonus_form()
    assert bonus.is_phone_error_displayed()


@allure.feature("Бонусная программа")
@allure.story("Валидация телефона")
@allure.title("TC25: Ошибка при слишком коротком телефоне")
def test_TC25_bonus_program_phone_too_short_shows_error(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.enter_bonus_username("Елена")
    bonus.enter_bonus_phone("+7999")
    bonus.submit_bonus_form()
    assert bonus.is_phone_error_displayed()


@allure.feature("Бонусная программа")
@allure.story("Валидация телефона")
@allure.title("TC26: Ошибка при слишком длинном телефоне")
def test_TC26_bonus_program_phone_too_long_shows_error(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.enter_bonus_username("Елена")
    bonus.enter_bonus_phone("+799912345678901234567")
    bonus.submit_bonus_form()
    assert bonus.is_phone_error_displayed()


@allure.feature("Бонусная программа")
@allure.story("Валидация телефона")
@allure.title("TC27: Ошибка при вводе телефона без знака '+'")
def test_TC27_bonus_program_phone_without_plus_shows_error(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.enter_bonus_username("Елена")
    bonus.enter_bonus_phone("7900123456")
    bonus.submit_bonus_form()
    assert bonus.is_phone_error_displayed()


@allure.feature("Бонусная программа")
@allure.story("Валидация формы")
@allure.title("TC28: Ошибка при отправке пустой формы")
def test_TC28_bonus_program_empty_form_shows_error(browser):
    browser.get("https://pizzeria.skillbox.cc/")
    base = BasePage(browser)
    base.go_to_my_account()
    auth = AuthPage(browser)
    auth.login("testuser2123", "Qwerty123!")
    main = MainPage(browser)
    main.go_to_bonus_program()
    bonus = BonusProgramPage(browser)
    bonus.submit_bonus_form()
    assert bonus.is_phone_error_displayed()
