from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

def test_cart(login_in_driver):
        driver = login_in_driver

        # agregar un producto al carrito
        driver.find_elements(By.CLASS_NAME, "btn_inventory")[0].click()    

        # verificar contador del carrito
        contador_cart = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")

        assert contador_cart.text == "1", "❌ El producto no se agrego correctamente."
        print(f"✅ El producto se agregó correctamente. \n🛒: {contador_cart.text}.")
        
        # obtener el nombre del producto agregado al carrito
        product_name = driver.find_elements(By.CLASS_NAME, "inventory_item_name")[0].text

        # ir al carrito
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

        # obtener el nombre del producto en el carrito
        cart_item = driver.find_elements(By.CLASS_NAME, "inventory_item_name")[0].text    

        # verificar que el producto agregado al carrito
        assert cart_item == product_name, "❌ El producto en el carrito no coincide"    
        print(f"✅ El producto: '{product_name}' se agregó correctamente.")                                                           


# pytest -s test/test_cart.py <-- Ejecutar este test en específico
