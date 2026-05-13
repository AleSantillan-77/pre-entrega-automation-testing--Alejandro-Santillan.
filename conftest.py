import pytest   
from selenium import webdriver
from utils.LoginPage import login


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    options.add_argument("--incognito")  # Ejecutar en modo headless (sin abrir ventana)

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()

@pytest.fixture
def login_in_driver(driver):
    login(driver)
    return driver   