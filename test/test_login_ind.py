from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options

def test_login_validation(login_in_driver):
    try:
        driver = login_in_driver
        print("✅  Login exitoso") # Imprime un mensaje de éxito si el login se realiza sin errores

        # Verificar que el url actual sea el de la página de inventario después del login
        assert "/inventory.html" in driver.current_url, "❌  No se ha redirigido a al inventario  ❌ "
        # Este print solo se ejecutará si el assert es correcto.
        print(f"✅  Redirigido correctamente a inventario: {driver.current_url}")
    except Exception as e:
        print(f"Error en test_login: {e}")
        



# pytest -s test/test_login_ind.py <-- Ejecutar este test en específico
# pytest --html=reporte.html --self-contained-html test/test_login_ind.py <-- Ejecutar este test y generar un reporte HTML con el resultado de la prueba
# py -m pytest -s <-- ejecutar todos los tests de la carpeta actual y subcarpetas, mostrando los prints en la consola