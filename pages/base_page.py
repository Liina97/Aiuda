"""
Clase base para todas las páginas (Page Object Model)
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from config.settings import DEFAULT_TIMEOUT
from utils.wait_utils import wait_for_page_load


class BasePage:
    """
    Clase base que contiene métodos comunes para todas las páginas.
    """
    
    def __init__(self, driver):
        """
        Inicializa la página base.
        
        Args:
            driver: Instancia del WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)
    
    def navigate_to(self, url):
        """
        Navega a una URL.
        
        Args:
            url: URL a la que navegar
        """
        self.driver.get(url)
        wait_for_page_load(self.driver)
    
    def find_element(self, locator, by=By.CSS_SELECTOR, timeout=DEFAULT_TIMEOUT):
        """
        Encuentra un elemento en la página.
        
        Args:
            locator: Selector del elemento
            by: Tipo de localizador (por defecto CSS_SELECTOR)
            timeout: Tiempo máximo de espera
        
        Returns:
            WebElement: Elemento encontrado
        """
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located((by, locator)))
    
    def find_elements(self, locator, by=By.CSS_SELECTOR, timeout=DEFAULT_TIMEOUT):
        """
        Encuentra múltiples elementos en la página.
        
        Args:
            locator: Selector de los elementos
            by: Tipo de localizador (por defecto CSS_SELECTOR)
            timeout: Tiempo máximo de espera
        
        Returns:
            list: Lista de elementos encontrados
        """
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.presence_of_element_located((by, locator)))
        return self.driver.find_elements(by, locator)
    
    def click_element(self, locator, by=By.CSS_SELECTOR, timeout=DEFAULT_TIMEOUT):
        """
        Hace clic en un elemento.
        
        Args:
            locator: Selector del elemento
            by: Tipo de localizador
            timeout: Tiempo máximo de espera
        """
        wait = WebDriverWait(self.driver, timeout)
        element = wait.until(EC.element_to_be_clickable((by, locator)))
        element.click()
    
    def send_keys(self, locator, text, by=By.CSS_SELECTOR, clear_first=True, timeout=DEFAULT_TIMEOUT):
        """
        Escribe texto en un elemento.
        
        Args:
            locator: Selector del elemento
            text: Texto a escribir
            by: Tipo de localizador
            clear_first: Si es True, limpia el campo antes de escribir
            timeout: Tiempo máximo de espera
        """
        element = self.find_element(locator, by, timeout)
        if clear_first:
            element.clear()
        element.send_keys(text)
    
    def get_text(self, locator, by=By.CSS_SELECTOR, timeout=DEFAULT_TIMEOUT):
        """
        Obtiene el texto de un elemento.
        
        Args:
            locator: Selector del elemento
            by: Tipo de localizador
            timeout: Tiempo máximo de espera
        
        Returns:
            str: Texto del elemento
        """
        element = self.find_element(locator, by, timeout)
        return element.text
    
    def is_element_visible(self, locator, by=By.CSS_SELECTOR, timeout=DEFAULT_TIMEOUT):
        """
        Verifica si un elemento es visible.
        
        Args:
            locator: Selector del elemento
            by: Tipo de localizador
            timeout: Tiempo máximo de espera
        
        Returns:
            bool: True si el elemento es visible, False en caso contrario
        """
        try:
            wait = WebDriverWait(self.driver, timeout)
            wait.until(EC.visibility_of_element_located((by, locator)))
            return True
        except:
            return False
    
    def scroll_to_element(self, locator, by=By.CSS_SELECTOR):
        """
        Hace scroll hasta un elemento.
        
        Args:
            locator: Selector del elemento
            by: Tipo de localizador
        """
        element = self.find_element(locator, by)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    def get_title(self):
        """
        Obtiene el título de la página.
        
        Returns:
            str: Título de la página
        """
        return self.driver.title
    
    def get_current_url(self):
        """
        Obtiene la URL actual.
        
        Returns:
            str: URL actual
        """
        return self.driver.current_url


