# Proyecto de automatización QA - Alejandro Santillan

## Softwares
1. Python
2. GitHub
3. Vscode


## Frames/plugins
1. Pytest
2. Selenium WebDriver
3. pytest-html
4. Live Server


## Instalación de frames dentro de Vscode.
1. Ejecutar desde la terminal: pip install pytest
2. Ejecutar desde la terminal: pip install selenium
3. Ejecutar desde la terminal: pip install pytest-html


## Carpetas/Archivos
tests: Carpeta para los archivos .py de prueba que se van a usar para testear.
Utils: Contiene la configuración del login.
Conftest.py: Contiene configuración del navegador (Brave)
pytest.ini: Contiene la configuración para la ejecución de los pytest (genera automaticamtne el archivo .HTML)

## Ejecucion de pruebas.
1. Ejecutar en la terminal de Vscode el siguiente comando: pytest -s test/test_inventory.py para ejecutar todos los test que contiene el script.
2. Luego de ejecutar el codigo se nos va a generar un archivo dentro de la carpeta con la extension .HTML (contiene los casos de pruebas ejecutados en formato HTML)
3. Abrir el archivo .HTML, al acceder al mismo podemos ver en detalle los casos de pruebas que fallan.

## Ejecución de login e inventario individual.
1. Ejecutar en la terminal de Vscode: pytest -s test/test_login_ind.py.

## Ejecución de login y SubMenu individual.
1. Ejecutar en la terminal de Vscode: pytest -s test/test_menu_ind.py.

## Archivos de pruebas(no usar).
- Test_inventarioOLD