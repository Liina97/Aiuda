"""
Page Object para la página principal de Ticketazo
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from config.settings import HOME_URL


class HomePage(BasePage):
    """
    Page Object para la página principal de ticketazo.com.ar
    """
    
    # Locators
    BODY = (By.TAG_NAME, "body")
    
    def __init__(self, driver):
        """
        Inicializa la página principal.
        
        Args:
            driver: Instancia del WebDriver
        """
        super().__init__(driver)
        self.url = HOME_URL
    
    def navigate(self):
        """
        Navega a la página principal.
        """
        self.navigate_to(self.url)
    
    def is_page_loaded(self):
        """
        Verifica que la página se haya cargado correctamente.
        
        Returns:
            bool: True si la página está cargada, False en caso contrario
        """
        try:
            return "ticketazo" in self.get_title().lower() or "ticketazo" in self.get_current_url().lower()
        except:
            return False
    
    def get_body_element(self):
        """
        Obtiene el elemento body de la página.
        
        Returns:
            WebElement: Elemento body
        """
        return self.find_element(self.BODY[1], by=self.BODY[0])

