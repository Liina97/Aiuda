"""
Page Object para la página de login de Ticketazo
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import LOGIN_URL, LOGIN_CREDENTIALS
import time


class LoginPage(BasePage):
    """
    Page Object para la página de login de ticketazo.com.ar
    """
    
    # Locators usando data-cy attributes
    FORM = (By.CSS_SELECTOR, "form")
    INPUT_EMAIL = (By.CSS_SELECTOR, 'input[data-cy="input-email"]')
    INPUT_PASSWORD = (By.CSS_SELECTOR, 'input[data-cy="input-password"]')
    BTN_LOGIN = (By.CSS_SELECTOR, 'button[data-cy="btn-login"]')
    BTN_GOOGLE_LOGIN = (By.CSS_SELECTOR, 'button[data-cy="btn-google-login"]')
    BTN_FORGOT_PASSWORD = (By.CSS_SELECTOR, 'button[data-cy="btn-forgot-password"]')
    BTN_REGISTER_USER = (By.CSS_SELECTOR, 'button[data-cy="btn-register-user"]')
    BTN_REGISTER_CLIENT = (By.CSS_SELECTOR, 'button[data-cy="btn-register-client"]')
    
    def __init__(self, driver):
        """
        Inicializa la página de login.
        
        Args:
            driver: Instancia del WebDriver
        """
        super().__init__(driver)
        self.url = LOGIN_URL
    
    def navigate(self):
        """
        Navega a la página de login.
        """
        self.navigate_to(self.url)
        # Esperar a que el formulario esté visible
        self.wait.until(EC.presence_of_element_located(self.INPUT_EMAIL))
        time.sleep(2)  # Espera adicional para recursos asíncronos
    
    def fill_email(self, email=LOGIN_CREDENTIALS["email"]):
        """Completa el campo de email"""
        self.send_keys(self.INPUT_EMAIL[1], email, by=self.INPUT_EMAIL[0])
    
    def fill_password(self, password=LOGIN_CREDENTIALS["password"]):
        """Completa el campo de contraseña"""
        self.send_keys(self.INPUT_PASSWORD[1], password, by=self.INPUT_PASSWORD[0])
    
    def click_login(self):
        """Hace clic en el botón de login"""
        self.click_element(self.BTN_LOGIN[1], by=self.BTN_LOGIN[0])
    
    def login(self, email=None, password=None):
        """
        Realiza el proceso completo de login.
        
        Args:
            email: Email para el login (por defecto usa LOGIN_CREDENTIALS)
            password: Contraseña para el login (por defecto usa LOGIN_CREDENTIALS)
        """
        if email is None:
            email = LOGIN_CREDENTIALS["email"]
        if password is None:
            password = LOGIN_CREDENTIALS["password"]
        
        self.fill_email(email)
        self.fill_password(password)
        self.click_login()
        time.sleep(2)  # Esperar a que se procese el login
    
    def is_logged_in(self):
        """
        Verifica si el usuario está logueado.
        Esto puede variar según cómo la aplicación indique que el usuario está logueado.
        Por ejemplo, puede verificar si hay un elemento de menú de usuario o si la URL cambió.
        
        Returns:
            bool: True si está logueado, False en caso contrario
        """
        try:
            # Esperar a que la URL cambie o aparezca algún elemento que indique login exitoso
            # Esto depende de cómo la aplicación redirige después del login
            time.sleep(2)
            current_url = self.driver.current_url
            # Si la URL cambió de /auth/login, probablemente el login fue exitoso
            if "/auth/login" not in current_url:
                return True
            return False
        except:
            return False


