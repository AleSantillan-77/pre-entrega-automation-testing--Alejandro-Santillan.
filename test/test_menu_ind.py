from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options

def test_menu(login_in_driver):
    try:
        driver = login_in_driver
        print("✅  Login exitoso") # Imprime un mensaje de éxito si el login se realiza sin errores

        # Verificar que el nombre "Products" sea correcto
        assert "Products" in driver.find_element(By.CLASS_NAME, "title").text, "❌ Texto incorrecto"
        # Este print solo se ejecutará si el assert es correcto.
        print(f"✅ Se encontró el texto esperado: '{driver.find_element(By.CLASS_NAME, "title").text}'")
    except Exception as e:
        print(f"Error en test_menu: {e}")




# pytest -s test/test_menu_ind.py <-- Ejecutar este test en específico
# pytest --html=reporte.html --self-contained-html test/test_menu_ind.py <-- Ejecutar este test y generar un reporte HTML con el resultado de la prueba
# py -m pytest -s <-- ejecutar todos los tests de la carpeta actual y subcarpetas, mostrando los prints en la consola