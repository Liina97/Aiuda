"""
Page Object para la página de registro de Ticketazo
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import REGISTRO_URL, TEST_DATA
import time


class RegistroPage(BasePage):
    """
    Page Object para la página de registro de ticketazo.com.ar
    """
    
    # Locators usando data-cy attributes
    FORM = (By.CSS_SELECTOR, "form")
    INPUT_NOMBRES = (By.CSS_SELECTOR, 'input[data-cy="input-nombres"]')
    INPUT_APELLIDO = (By.CSS_SELECTOR, 'input[data-cy="input-apellido"]')
    INPUT_TELEFONO = (By.CSS_SELECTOR, 'input[data-cy="input-telefono"]')
    INPUT_DNI = (By.CSS_SELECTOR, 'input[data-cy="input-dni"]')
    SELECT_PROVINCIA = (By.CSS_SELECTOR, 'input[data-cy="select-provincia"]')
    SELECT_LOCALIDAD = (By.CSS_SELECTOR, 'input[data-cy="select-localidad"]')
    INPUT_FECHA_NACIMIENTO = (By.CSS_SELECTOR, '[data-cy="input-fecha-nacimiento"]')
    BTN_CALENDARIO = (By.CSS_SELECTOR, '[data-cy="input-fecha-nacimiento"] button[aria-label="Calendario"]')
    SEGMENT_DAY = (By.CSS_SELECTOR, '[data-cy="input-fecha-nacimiento"] [data-type="day"]')
    SEGMENT_MONTH = (By.CSS_SELECTOR, '[data-cy="input-fecha-nacimiento"] [data-type="month"]')
    SEGMENT_YEAR = (By.CSS_SELECTOR, '[data-cy="input-fecha-nacimiento"] [data-type="year"]')
    INPUT_EMAIL = (By.CSS_SELECTOR, 'input[data-cy="input-email"]')
    INPUT_CONFIRMAR_EMAIL = (By.CSS_SELECTOR, 'input[data-cy="input-confirmar-email"]')
    INPUT_PASSWORD = (By.CSS_SELECTOR, 'input[data-cy="input-password"]')
    INPUT_REPETIR_PASSWORD = (By.CSS_SELECTOR, 'input[data-cy="input-repetir-password"]')
    BTN_REGISTRARSE = (By.CSS_SELECTOR, 'button[data-cy="btn-registrarse"]')
    
    def __init__(self, driver):
        """
        Inicializa la página de registro.
        
        Args:
            driver: Instancia del WebDriver
        """
        super().__init__(driver)
        self.url = REGISTRO_URL
    
    def navigate(self):
        """
        Navega a la página de registro.
        """
        self.navigate_to(self.url)
        # Esperar a que el formulario esté visible
        self.wait.until(EC.presence_of_element_located(self.FORM))
        time.sleep(2)  # Espera adicional para recursos asíncronos
    
    def fill_nombres(self, nombres=TEST_DATA["nombres"]):
        """Completa el campo de nombres"""
        self.send_keys(self.INPUT_NOMBRES[1], nombres, by=self.INPUT_NOMBRES[0])
    
    def fill_apellido(self, apellido=TEST_DATA["apellido"]):
        """Completa el campo de apellido"""
        self.send_keys(self.INPUT_APELLIDO[1], apellido, by=self.INPUT_APELLIDO[0])
    
    def fill_telefono(self, telefono=TEST_DATA["telefono"]):
        """Completa el campo de teléfono"""
        self.send_keys(self.INPUT_TELEFONO[1], telefono, by=self.INPUT_TELEFONO[0])
    
    def fill_dni(self, dni=TEST_DATA["dni"]):
        """Completa el campo de DNI"""
        self.send_keys(self.INPUT_DNI[1], dni, by=self.INPUT_DNI[0])
    
    def fill_provincia(self, provincia=TEST_DATA["provincia"]):
        """Completa el campo de provincia"""
        provincia_input = self.wait.until(EC.element_to_be_clickable((self.SELECT_PROVINCIA[0], self.SELECT_PROVINCIA[1])))
        provincia_input.click()
        time.sleep(1)
        provincia_input.send_keys(provincia)
        time.sleep(1)
        provincia_input.send_keys(Keys.ENTER)
    
    def fill_localidad(self, localidad=TEST_DATA["localidad"]):
        """Completa el campo de localidad"""
        localidad_input = self.wait.until(EC.element_to_be_clickable((self.SELECT_LOCALIDAD[0], self.SELECT_LOCALIDAD[1])))
        localidad_input.click()
        time.sleep(1)
        localidad_input.send_keys(localidad)
        time.sleep(1)
        localidad_input.send_keys(Keys.ENTER)
    
    def fill_fecha_nacimiento(self, dia=None, mes=None, año=None, usar_calendario=False):
        """
        Completa el campo de fecha de nacimiento.
        
        Args:
            dia: Día (por defecto usa TEST_DATA)
            mes: Mes (por defecto usa TEST_DATA)
            año: Año (por defecto usa TEST_DATA)
            usar_calendario: Si es True, usa el calendario visual. Si es False, usa data-type directamente.
        """
        if dia is None:
            dia = TEST_DATA["fecha_nacimiento"]["dia"]
        if mes is None:
            mes = TEST_DATA["fecha_nacimiento"]["mes"]
        if año is None:
            año = TEST_DATA["fecha_nacimiento"]["año"]
        
        if usar_calendario:
            self._fill_fecha_con_calendario(dia, mes, año)
        else:
            self._fill_fecha_con_data_type(dia, mes, año)
    
    def _fill_fecha_con_data_type(self, dia, mes, año):
        """
        Completa la fecha usando los elementos con data-type directamente.
        """
        # Formatear valores
        dia = str(dia).zfill(2)
        mes = str(mes).zfill(2)
        año = str(año)
        
        # Scroll para ver el campo
        self.driver.execute_script("window.scrollTo(0, 500);")
        time.sleep(0.3)
        
        # Usar JavaScript para establecer todos los valores de una vez
        self.driver.execute_script("""
            const dayElement = document.querySelector('[data-cy="input-fecha-nacimiento"] [data-type="day"]');
            const monthElement = document.querySelector('[data-cy="input-fecha-nacimiento"] [data-type="month"]');
            const yearElement = document.querySelector('[data-cy="input-fecha-nacimiento"] [data-type="year"]');
            const hiddenInput = document.querySelector('[data-cy="input-fecha-nacimiento"] input[type="hidden"]');
            
            // Función para actualizar un elemento
            function updateElement(element, value) {
                if (element) {
                    element.textContent = value;
                    element.innerText = value;
                    element.dispatchEvent(new Event('input', { bubbles: true }));
                    element.dispatchEvent(new Event('change', { bubbles: true }));
                    element.dispatchEvent(new Event('blur', { bubbles: true }));
                }
            }
            
            // Actualizar día, mes y año
            updateElement(dayElement, arguments[0]);
            updateElement(monthElement, arguments[1]);
            updateElement(yearElement, arguments[2]);
            
            // Actualizar input hidden si existe
            if (hiddenInput) {
                hiddenInput.value = arguments[2] + '-' + arguments[1] + '-' + arguments[0];
                hiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                hiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
        """, dia, mes, año)
        
        time.sleep(0.5)
    
    def _fill_fecha_con_calendario(self, dia, mes, año):
        """
        Completa la fecha usando el calendario visual.
        """
        # Convertir a enteros para comparaciones
        dia_int = int(dia)
        mes_int = int(mes)
        año_int = int(año)
        
        # Nombres de meses en español (minúsculas)
        mes_nombres = ["enero", "febrero", "marzo", "abril", "mayo", "junio", 
                      "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
        mes_nombre = mes_nombres[mes_int - 1]
        
        # Scroll para ver el campo
        self.driver.execute_script("window.scrollTo(0, 500);")
        time.sleep(0.3)
        
        # Hacer clic en el botón del calendario
        boton_calendario = self.wait.until(
            EC.element_to_be_clickable((self.BTN_CALENDARIO[0], self.BTN_CALENDARIO[1]))
        )
        boton_calendario.click()
        time.sleep(1.5)  # Esperar a que se abra el calendario
        
        # Buscar el día en el calendario
        # El elemento tiene estructura: <span role="button" aria-label="lunes, 3 de noviembre de 2025"><span>3</span></span>
        try:
            # Buscar por aria-label que contiene el día, mes y año
            dia_element = self.wait.until(
                EC.element_to_be_clickable((
                    By.XPATH, 
                    f"//span[@role='button' and contains(@aria-label, '{dia_int}') and contains(@aria-label, '{mes_nombre}') and contains(@aria-label, '{año_int}')]"
                ))
            )
            
            # Scroll al elemento y hacer clic
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", dia_element)
            time.sleep(0.3)
            dia_element.click()
            time.sleep(0.5)
            
        except Exception:
            # Si no encontramos por aria-label completo, buscar por el número del día dentro del span
            try:
                dia_elements = self.driver.find_elements(By.XPATH, 
                    f"//span[@role='button']//span[text()='{dia_int}']/ancestor::span[@role='button'][1]")
                
                for elem in dia_elements:
                    if elem.is_displayed():
                        # Verificar que no esté deshabilitado
                        aria_disabled = elem.get_attribute("aria-disabled")
                        classes = elem.get_attribute("class") or ""
                        
                        if (aria_disabled != "true" and 
                            "data-[disabled=true]" not in classes and
                            "data-[unavailable=true]" not in classes):
                            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", elem)
                            time.sleep(0.3)
                            elem.click()
                            time.sleep(0.5)
                            break
            except Exception as e:
                print(f"[FECHA] Error al seleccionar fecha del calendario: {e}")
        
        # Cerrar el calendario si es necesario (presionar Escape)
        try:
            self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
            time.sleep(0.3)
        except:
            pass
    
    def fill_email(self, email):
        """Completa el campo de email"""
        self.driver.execute_script("window.scrollTo(0, 700);")
        time.sleep(0.5)
        self.send_keys(self.INPUT_EMAIL[1], email, by=self.INPUT_EMAIL[0])
    
    def fill_confirmar_email(self, email):
        """Completa el campo de confirmar email"""
        self.send_keys(self.INPUT_CONFIRMAR_EMAIL[1], email, by=self.INPUT_CONFIRMAR_EMAIL[0])
    
    def fill_password(self, password=TEST_DATA["password"]):
        """Completa el campo de contraseña"""
        self.send_keys(self.INPUT_PASSWORD[1], password, by=self.INPUT_PASSWORD[0])
    
    def fill_repetir_password(self, password=TEST_DATA["password"]):
        """Completa el campo de repetir contraseña"""
        self.send_keys(self.INPUT_REPETIR_PASSWORD[1], password, by=self.INPUT_REPETIR_PASSWORD[0])
    
    def fill_all_fields(self, email):
        """
        Completa todos los campos del formulario.
        
        Args:
            email: Email único para el registro
        """
        self.fill_nombres()
        self.fill_apellido()
        self.fill_telefono()
        self.fill_dni()
        self.fill_provincia()
        self.fill_localidad()
        self.fill_fecha_nacimiento()
        self.fill_email(email)
        self.fill_confirmar_email(email)
        self.fill_password()
        self.fill_repetir_password()
    
    def click_registrarse(self):
        """Hace clic en el botón de registrarse"""
        self.click_element(self.BTN_REGISTRARSE[1], by=self.BTN_REGISTRARSE[0])

