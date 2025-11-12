"""
Gestión centralizada de drivers de Selenium
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config.settings import HEADLESS, CHROME_OPTIONS


def create_chrome_driver(headless=None):
    """
    Crea y configura un driver de Chrome.
    
    Args:
        headless: Si es True, ejecuta en modo headless. Si es None, usa la configuración de settings.
    
    Returns:
        webdriver.Chrome: Instancia del driver configurado
    """
    chrome_options = Options()
    
    # Usar el parámetro headless o la configuración global
    if headless is None:
        headless = HEADLESS
    
    if headless:
        chrome_options.add_argument('--headless')
    
    # Agregar opciones de Chrome
    for option in CHROME_OPTIONS:
        chrome_options.add_argument(option)
    
    # Opciones experimentales para evitar detección de automatización
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    # Usar webdriver-manager para gestionar el driver automáticamente
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Maximizar la ventana
    driver.maximize_window()
    
    return driver


