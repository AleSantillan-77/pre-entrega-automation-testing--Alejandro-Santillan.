from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options

def test_inventory(login_in_driver):
    try:
        driver = login_in_driver
        print("✅  Login exitoso") # Imprime un mensaje de éxito si el login se realiza sin errores

        # Verificar que el título de la página de inventario sea correcto
        assert "Swag Labs" in driver.title, "❌  El título de la página no es correcto"
        print(f"✅  Se encontró el texto esperado: '{driver.title}'")
    except Exception as e:
        print(f"Error en test_inventory: {e}")




# pytest -s test/test_inventory.py <-- Ejecutar este test (ejecuta todas las pruebas)
# pytest --html=reporte.html --self-contained-html test/test_inventory.py <-- Ejecutar este test y generar un reporte HTML con el resultado de la prueba
# py -m pytest -s <-- ejecutar todos los tests de la carpeta actual y subcarpetas, mostrando los prints en la consola