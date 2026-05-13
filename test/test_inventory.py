from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

@pytest.fixture
def driver_logged(login_in_driver):
    driver = login_in_driver
    print("✅  Login exitoso") # Imprime un mensaje de éxito si el login se realiza sin errores
    print("")
    return login_in_driver


#-- Test para validar el título de la página. --#
def test_inventory_title(driver_logged):
    title = driver_logged.title
    assert title == "Swag Labs", f"❌ El título de la página es incorrecto. '{title}'"
    print(f"✅ El título de la página es correcto: '{title}'")


#-- Test para validar que exista al menos un producto en el inventario. --#
def test_inventory_items(driver_logged):
    items = driver_logged.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(items) > 0, "❌ No se encontraron productos en el inventario."
    print(f"✅ Se encontraron {len(items)} productos en el inventario.")


#-- Test para validar que exista al menos un producto y mostrar su información. --#
def test_item_listed(driver_logged):
    items = driver_logged.find_elements(By.CLASS_NAME, "inventory_item")
    
    # Verificamos que existan resultados.
    assert len(items) > 0, "❌ No se encontraron productos en el inventario."
    
    # Accedemos al primer elemento.
    item = items[0]
    
    # Buscamos el nombre.
    name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
    price = item.find_element(By.CLASS_NAME, "inventory_item_price").text
    
    # 5. Listamos en consola el nombre y precio del producto.
    print(f"\n✅ Se encontraron {len(items)} productos.")
    print(f"\nNombre del 1er producto: 📋 {name}")
    print(f"Precio del 1er producto: 💰 {price}")


#-- Test para validar que el producto se agregue correctamente al carrito. --#
def test_cart(driver_logged):
    driver = driver_logged  

    # agregar un producto al carrito
    driver.find_elements(By.CLASS_NAME, "btn_inventory")[0].click()

    # verificar contador del carrito
    contador_cart = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert contador_cart.text == "1", "❌ El producto no se agrego correctamente."
    print(f"✅ El producto se agregó correctamente, 🛒 contador : {contador_cart.text}.")

    # obtener el nombre del producto agregado al carrito
    product_name = driver.find_elements(By.CLASS_NAME, "inventory_item_name")[0].text

    # ir al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # obtener el nombre del producto en el carrito
    cart_item = driver.find_elements(By.CLASS_NAME, "inventory_item_name")[0].text 
     
    # verificar que el producto agregado al carrito coincide con el producto en el carrito
    assert cart_item == product_name, "❌ El producto en el carrito no coincide"    
    print(f"✅ El producto: '{product_name}' se agregó correctamente.") 



# pytest -s test/test_inventory.py <-- Ejecutar este test (ejecuta todas las pruebas desde la terminal)

# pytest -s test/test_inventory.py::test_inventory_title <-- Valida que el título de la página sea correcto.
# pytest -s test/test_inventory.py::test_inventory_items <-- Valida que exista al menos un producto en el inventario.
# pytest -s test/test_inventory.py::test_item_listed <-- Valida que exista al menos un producto y muestra su nombre y precio en la terminal.
# pytest -s test/test_inventory.py::test_cart <-- Valida que el producto se agregue correctamente al carrito.

