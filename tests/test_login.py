from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_com_sucesso():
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

        titulo = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        )

        assert titulo.text == "Products", (
            "A página de produtos não foi carregada após o login."
        )
    finally:
        driver.quit()


def test_login_com_senha_invalida():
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
        campo_senha.send_keys("senhaincorreta")

        botao_login = wait.until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        )
        botao_login.click()

        mensagem_erro = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, '[data-test="error"]')
            )
        )

        assert mensagem_erro.text == (
            "Epic sadface: Username and password do not match any user in this service"
        ), "A mensagem esperada para senha inválida não foi exibida."

        assert "inventory.html" not in driver.current_url, (
            "O usuário foi autenticado indevidamente com uma senha inválida."
        )
    finally:
        driver.quit()


def test_login_usuario_bloqueado():
    driver = webdriver.Chrome()
    try:
        wait = WebDriverWait(driver, 10)

        driver.get("https://www.saucedemo.com")

        campo_usuario = wait.until(
            EC.visibility_of_element_located((By.ID, "user-name"))
        )
        campo_usuario.send_keys("locked_out_user")

        campo_senha = wait.until(
            EC.visibility_of_element_located((By.ID, "password"))
        )
        campo_senha.send_keys("secret_sauce")

        botao_login = wait.until(
            EC.element_to_be_clickable((By.ID, "login-button"))
        )
        botao_login.click()

        mensagem_erro = wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, '[data-test="error"]')
            )
        )

        assert mensagem_erro.text == (
            "Epic sadface: Sorry, this user has been locked out."
        ), "A mensagem esperada para usuário bloqueado não foi exibida."
    finally:
        driver.quit()