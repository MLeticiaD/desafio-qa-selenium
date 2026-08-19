from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_adicionar_produto_ao_carrinho():
    driver = webdriver.Chrome()
    try:
        wait = WebDriverWait(driver, 10)

        driver.get("https://www.saucedemo.com")

        campo_usuario = wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        )
        campo_usuario.send_keys("standard_user")

        campo_senha = wait.until(
            EC.visibility_of_element_located((By.ID, "password"))
        )
        campo_senha.send_keys("secret_sauce")

        botao_login = wait.until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        )
        botao_login.click()

        botao_adicionar = wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-backpack")
            )
        )
        botao_adicionar.click()

        contador_carrinho = wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "shopping_cart_badge")
            )
        )

        assert contador_carrinho.text == "1", (
            "O contador do carrinho não foi atualizado para 1."
        )
    finally:
        driver.quit()