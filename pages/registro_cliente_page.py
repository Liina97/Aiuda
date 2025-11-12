"""
Page Object para la página de registro de cliente de Ticketazo
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import REGISTRO_CLIENTE_URL, TEST_DATA_CLIENTE
import time


class RegistroClientePage(BasePage):
    """
    Page Object para la página de registro de cliente de ticketazo.com.ar
    """
    
    # Locators usando data-cy attributes
    FORM = (By.CSS_SELECTOR, "form")
    INPUT_RAZON_SOCIAL = (By.CSS_SELECTOR, 'input[data-cy="input-razon-social"]')
    INPUT_CUIT = (By.CSS_SELECTOR, 'input[data-cy="input-cuit"]')
    SELECT_PROVINCIA = (By.CSS_SELECTOR, 'input[data-cy="select-provincia"]')
    SELECT_LOCALIDAD = (By.CSS_SELECTOR, 'input[data-cy="select-localidad"]')
    INPUT_DIRECCION = (By.CSS_SELECTOR, 'input[data-cy="input-direccion"]')
    INPUT_TELEFONO = (By.CSS_SELECTOR, 'input[data-cy="input-telefono"]')
    INPUT_EMAIL = (By.CSS_SELECTOR, 'input[data-cy="input-email"]')
    INPUT_CONFIRMAR_EMAIL = (By.CSS_SELECTOR, 'input[data-cy="input-confirmar-email"]')
    INPUT_PASSWORD = (By.CSS_SELECTOR, 'input[data-cy="input-password"]')
    INPUT_REPETIR_PASSWORD = (By.CSS_SELECTOR, 'input[data-cy="input-repetir-password"]')
    SWITCH_ESTABLECIMIENTO = (By.CSS_SELECTOR, 'label[data-cy="switch-establecimiento"] input[type="checkbox"]')
    BTN_REGISTRARSE = (By.CSS_SELECTOR, 'button[data-cy="btn-registrarse"]')
    
    def __init__(self, driver):
        """
        Inicializa la página de registro de cliente.
        
        Args:
            driver: Instancia del WebDriver
        """
        super().__init__(driver)
        self.url = REGISTRO_CLIENTE_URL
    
    def navigate(self):
        """
        Navega a la página de registro de cliente.
        """
        self.navigate_to(self.url)
        # Esperar a que el formulario esté visible
        self.wait.until(EC.presence_of_element_located(self.FORM))
        time.sleep(2)  # Espera adicional para recursos asíncronos
    
    def fill_razon_social(self, razon_social=TEST_DATA_CLIENTE["razon_social"]):
        """Completa el campo de razón social"""
        self.send_keys(self.INPUT_RAZON_SOCIAL[1], razon_social, by=self.INPUT_RAZON_SOCIAL[0])
    
    def fill_cuit(self, cuit=TEST_DATA_CLIENTE["cuit"]):
        """Completa el campo de CUIT"""
        self.send_keys(self.INPUT_CUIT[1], cuit, by=self.INPUT_CUIT[0])
    
    def fill_provincia(self, provincia=TEST_DATA_CLIENTE["provincia"]):
        """Completa el campo de provincia"""
        provincia_input = self.wait.until(EC.element_to_be_clickable((self.SELECT_PROVINCIA[0], self.SELECT_PROVINCIA[1])))
        provincia_input.click()
        time.sleep(1)
        provincia_input.send_keys(provincia)
        time.sleep(1)
        provincia_input.send_keys(Keys.ENTER)
    
    def fill_localidad(self, localidad=TEST_DATA_CLIENTE["localidad"]):
        """Completa el campo de localidad"""
        localidad_input = self.wait.until(EC.element_to_be_clickable((self.SELECT_LOCALIDAD[0], self.SELECT_LOCALIDAD[1])))
        localidad_input.click()
        time.sleep(1)
        localidad_input.send_keys(localidad)
        time.sleep(1)
        localidad_input.send_keys(Keys.ENTER)
    
    def fill_direccion(self, direccion=TEST_DATA_CLIENTE["direccion"]):
        """Completa el campo de dirección"""
        self.send_keys(self.INPUT_DIRECCION[1], direccion, by=self.INPUT_DIRECCION[0])
    
    def fill_telefono(self, telefono=TEST_DATA_CLIENTE["telefono"]):
        """Completa el campo de teléfono"""
        self.send_keys(self.INPUT_TELEFONO[1], telefono, by=self.INPUT_TELEFONO[0])
    
    def fill_email(self, email):
        """Completa el campo de email"""
        self.driver.execute_script("window.scrollTo(0, 600);")
        time.sleep(0.5)
        self.send_keys(self.INPUT_EMAIL[1], email, by=self.INPUT_EMAIL[0])
    
    def fill_confirmar_email(self, email):
        """Completa el campo de confirmar email"""
        self.send_keys(self.INPUT_CONFIRMAR_EMAIL[1], email, by=self.INPUT_CONFIRMAR_EMAIL[0])
    
    def fill_password(self, password=TEST_DATA_CLIENTE["password"]):
        """Completa el campo de contraseña"""
        self.send_keys(self.INPUT_PASSWORD[1], password, by=self.INPUT_PASSWORD[0])
    
    def fill_repetir_password(self, password=TEST_DATA_CLIENTE["password"]):
        """Completa el campo de repetir contraseña"""
        self.send_keys(self.INPUT_REPETIR_PASSWORD[1], password, by=self.INPUT_REPETIR_PASSWORD[0])
    
    def toggle_establecimiento(self, activar=TEST_DATA_CLIENTE["tiene_establecimiento"]):
        """
        Activa o desactiva el switch de establecimiento propio.
        
        Args:
            activar: Si es True, activa el switch. Si es False, lo desactiva.
        """
        try:
            # Buscar el label primero, luego el input dentro
            switch_label = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'label[data-cy="switch-establecimiento"]'))
            )
            switch_input = switch_label.find_element(By.CSS_SELECTOR, 'input[type="checkbox"]')
            is_checked = switch_input.is_selected()
            
            if activar and not is_checked:
                switch_label.click()  # Hacer clic en el label para activar
                time.sleep(0.3)
            elif not activar and is_checked:
                switch_label.click()  # Hacer clic en el label para desactivar
                time.sleep(0.3)
        except Exception as e:
            print(f"[SWITCH] No se pudo interactuar con el switch de establecimiento: {e}")
            # Continuar sin error si el switch no es crítico
    
    def fill_all_fields(self, email, tiene_establecimiento=None):
        """
        Completa todos los campos del formulario de registro de cliente.
        
        Args:
            email: Email único para el registro
            tiene_establecimiento: Si se proporciona, establece el switch. Si es None, usa TEST_DATA_CLIENTE.
        """
        self.fill_razon_social()
        self.fill_cuit()
        self.fill_provincia()
        self.fill_localidad()
        self.fill_direccion()
        self.fill_telefono()
        self.fill_email(email)
        self.fill_confirmar_email(email)
        self.fill_password()
        self.fill_repetir_password()
        
        # El switch es opcional, intentar configurarlo pero no fallar si no se encuentra
        try:
            if tiene_establecimiento is not None:
                self.toggle_establecimiento(tiene_establecimiento)
            else:
                self.toggle_establecimiento()
        except:
            pass  # Continuar si el switch no es crítico
    
    def click_registrarse(self):
        """Hace clic en el botón de registrarse"""
        self.click_element(self.BTN_REGISTRARSE[1], by=self.BTN_REGISTRARSE[0])

