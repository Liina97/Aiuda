"""
Utilidades para esperas en Selenium
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from config.settings import DEFAULT_TIMEOUT


def wait_for_page_load(driver, timeout=DEFAULT_TIMEOUT):
    """
    Espera a que la página cargue completamente.
    
    Args:
        driver: Instancia del WebDriver
        timeout: Tiempo máximo de espera en segundos
    """
    wait = WebDriverWait(driver, timeout)
    
    # Esperar a que el documento esté listo
    wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
    
    # Esperar a que el body esté presente y visible
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    wait.until(EC.visibility_of_element_located((By.TAG_NAME, "body")))


def wait_for_element(driver, locator, timeout=DEFAULT_TIMEOUT, by=By.CSS_SELECTOR):
    """
    Espera a que un elemento esté presente y visible.
    
    Args:
        driver: Instancia del WebDriver
        locator: Selector del elemento
        timeout: Tiempo máximo de espera en segundos
        by: Tipo de localizador (por defecto CSS_SELECTOR)
    
    Returns:
        WebElement: Elemento encontrado
    """
    wait = WebDriverWait(driver, timeout)
    return wait.until(EC.presence_of_element_located((by, locator)))


def wait_for_element_clickable(driver, locator, timeout=DEFAULT_TIMEOUT, by=By.CSS_SELECTOR):
    """
    Espera a que un elemento sea clickeable.
    
    Args:
        driver: Instancia del WebDriver
        locator: Selector del elemento
        timeout: Tiempo máximo de espera en segundos
        by: Tipo de localizador (por defecto CSS_SELECTOR)
    
    Returns:
        WebElement: Elemento encontrado
    """
    wait = WebDriverWait(driver, timeout)
    return wait.until(EC.element_to_be_clickable((by, locator)))


