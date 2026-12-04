import json
from pathlib import Path
import pytest
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import get_logger

logger = get_logger("test_ui_saucedemo")
DATA_PATH = Path("data/login_data.json")


def load_login_data():
    with open(DATA_PATH, encoding="utf-8") as file:
        return json.load(file)


LOGIN_DATA = load_login_data()


def test_login_exitoso(driver):
    logger.info("Iniciando prueba: login exitoso con usuario estándar")
    login_page = LoginPage(driver)
    login_page.load()

    valid = LOGIN_DATA["valid_user"]
    login_page.login(valid["username"], valid["password"])

    inventory_page = InventoryPage(driver)
    assert valid["expected_url_part"] in driver.current_url
    assert inventory_page.get_title() == "Products"
    logger.info("Login exitoso validado")


@pytest.mark.parametrize(
    "case",
    LOGIN_DATA["invalid_users"],
    ids=[item["case_name"] for item in LOGIN_DATA["invalid_users"]],
)
def test_login_invalido(driver, case):
    logger.info(f"Iniciando prueba negativa de login: {case['case_name']}")
    login_page = LoginPage(driver)
    login_page.load()
    login_page.login(case["username"], case["password"])

    error_text = login_page.get_error_message()
    assert case["expected_error"] in error_text
    logger.info(f"Error esperado verificado para {case['case_name']}")


def test_agregar_producto_al_carrito(driver):
    logger.info("Iniciando prueba: agregar producto al carrito")
    login_page = LoginPage(driver)
    login_page.load()
    valid = LOGIN_DATA["valid_user"]
    login_page.login(valid["username"], valid["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()

    assert inventory_page.get_cart_count() == "1"
    logger.info("Producto agregado y contador del carrito en 1")


def test_navegar_al_carrito(driver):
    logger.info("Iniciando prueba: navegar a la vista del carrito")
    login_page = LoginPage(driver)
    login_page.load()
    valid = LOGIN_DATA["valid_user"]
    login_page.login(valid["username"], valid["password"])

    inventory_page = InventoryPage(driver)
    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()

    assert "cart.html" in driver.current_url
    logger.info("Navegación a cart.html verificada")


def test_pagina_login_visible(driver):
    logger.info("Iniciando prueba: carga de pantalla de login")
    login_page = LoginPage(driver)
    login_page.load()

    assert "Swag Labs" in driver.title
    assert login_page.find(login_page.LOGIN_BUTTON).is_displayed()
    logger.info("Pantalla de login cargada correctamente")