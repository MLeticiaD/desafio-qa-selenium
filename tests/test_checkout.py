from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_compra_completa():
    driver = webdriver.Chrome()
    try:
        wait = WebDriverWait(driver, 10)
        driver.get("https://www.saucedemo.com")

        # Login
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

        # Adicionar produto ao carrinho
        botao_adicionar = wait.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-sauce-labs-backpack")
            )
        )
        botao_adicionar.click()

        # Abrir carrinho
        carrinho = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
        )
        carrinho.click()

        # Iniciar checkout
        botao_checkout = wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        )
        botao_checkout.click()

        # Preencher dados de entrega
        campo_nome = wait.until(
            EC.visibility_of_element_located((By.ID, "first-name"))
        )
        campo_nome.send_keys("Leticia")
        campo_sobrenome = wait.until(
            EC.visibility_of_element_located((By.ID, "last-name"))
        )
        campo_sobrenome.send_keys("Teste")
        campo_cep = wait.until(
            EC.visibility_of_element_located((By.ID, "postal-code"))
        )
        campo_cep.send_keys("58000-000")

        # Continuar checkout
        botao_continuar = wait.until(
            EC.element_to_be_clickable((By.ID, "continue"))
        )
        botao_continuar.click()

        # Finalizar compra
        botao_finalizar = wait.until(
            EC.element_to_be_clickable((By.ID, "finish"))
        )
        botao_finalizar.click()

        # Verificar confirmação da compra
        mensagem_confirmacao = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
        )
        assert mensagem_confirmacao.text == "Thank you for your order!", (
            "A mensagem de confirmação da compra não foi exibida."
        )
    finally:
        driver.quit()