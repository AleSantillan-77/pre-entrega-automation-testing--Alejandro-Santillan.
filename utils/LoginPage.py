from selenium import webdriver
from selenium.webdriver.common.by import By 

def login(driver):
    #ingreso a la website de prueba
    driver.get("https://www.saucedemo.com/")# 3. Ejecución de la prueba

    #ingreso usuario
    usuario = driver.find_element(By.ID, "user-name")
    usuario.send_keys("standard_user")

    #ingreso contraseña
    password = driver.find_element(By.ID, "password")
    password.send_keys("secret_sauce")

    #click en el botón de login
    boton = driver.find_element(By.ID, "login-button").click()