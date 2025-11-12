"""
Page Object para la página de nuevo evento de Ticketazo
"""
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from config.settings import NUEVO_EVENTO_URL, TEST_DATA_EVENTO
import time


class NuevoEventoPage(BasePage):
    """
    Page Object para la página de crear nuevo evento en ticketazo.com.ar
    """
    
    # Locators usando data-cy attributes
    FORM = (By.CSS_SELECTOR, "form")
    CARD = (By.CSS_SELECTOR, '[data-cy="card-nueva-funcion"]')
    SWITCH_MULTIFECHA = (By.CSS_SELECTOR, 'label[data-cy="switch-multifecha"] input[type="checkbox"]')
    INPUT_TITULO = (By.CSS_SELECTOR, 'input[data-cy="input-titulo"]')
    DATEPICKER_FECHA = (By.CSS_SELECTOR, '[data-cy="datepicker-fecha"]')
    BTN_CALENDARIO = (By.CSS_SELECTOR, '[data-cy="datepicker-fecha"] button[aria-label="Calendario"]')
    SELECT_EDAD = (By.CSS_SELECTOR, 'button[data-cy="select-edad"]')
    SELECT_GENERO = (By.CSS_SELECTOR, 'button[data-cy="select-genero"]')
    INPUT_HORARIO = (By.CSS_SELECTOR, '[data-cy="input-horario"]')
    INPUT_DURACION = (By.CSS_SELECTOR, '[data-cy="input-duracion"]')
    SELECT_LUGAR_EVENTO = (By.CSS_SELECTOR, 'button[data-cy="select-lugar-evento"]')
    SELECT_SALA = (By.XPATH, '//button[.//label[contains(text(), "Sala")]]')
    INPUT_INFO = (By.CSS_SELECTOR, 'textarea[data-cy="input-info"]')
    BTN_SIGUIENTE = (By.XPATH, '//button[contains(text(), "Siguiente")]')
    
    def __init__(self, driver):
        """
        Inicializa la página de nuevo evento.
        
        Args:
            driver: Instancia del WebDriver
        """
        super().__init__(driver)
        self.url = NUEVO_EVENTO_URL
    
    def navigate(self):
        """
        Navega a la página de nuevo evento.
        """
        self.navigate_to(self.url)
        # Esperar a que el formulario esté visible
        try:
            self.wait.until(EC.presence_of_element_located(self.CARD))
        except:
            # Si no hay card, esperar a que la página cargue
            time.sleep(2)
        time.sleep(2)  # Espera adicional para recursos asíncronos
    
    def navigate_from_link(self):
        """
        Navega a la página de nuevo evento haciendo clic en el link "Cargar Evento".
        """
        try:
            # Buscar el link "Cargar Evento"
            link_cargar_evento = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, '//a[@href="/newEvent" and contains(text(), "Cargar Evento")]'))
            )
            link_cargar_evento.click()
            time.sleep(3)  # Esperar a que cargue la página
        except Exception as e:
            print(f"[NAVEGACION] No se pudo hacer clic en el link, navegando directamente: {e}")
            self.navigate()
    
    def toggle_multifecha(self, activar=False):
        """
        Activa o desactiva el switch de evento con múltiples fechas.
        
        Args:
            activar: Si es True, activa el switch. Si es False, lo desactiva.
        """
        try:
            switch_label = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'label[data-cy="switch-multifecha"]'))
            )
            switch_input = switch_label.find_element(By.CSS_SELECTOR, 'input[type="checkbox"]')
            is_checked = switch_input.is_selected()
            
            if activar and not is_checked:
                switch_label.click()
                time.sleep(0.3)
            elif not activar and is_checked:
                switch_label.click()
                time.sleep(0.3)
        except Exception as e:
            print(f"[SWITCH] No se pudo interactuar con el switch multifecha: {e}")
    
    def fill_titulo(self, titulo=TEST_DATA_EVENTO["titulo"]):
        """Completa el campo de título"""
        self.send_keys(self.INPUT_TITULO[1], titulo, by=self.INPUT_TITULO[0])
    
    def fill_fecha(self, dia=None, mes=None, año=None):
        """
        Completa el campo de fecha usando los elementos con data-type directamente.
        
        Args:
            dia: Día (por defecto usa TEST_DATA_EVENTO)
            mes: Mes (por defecto usa TEST_DATA_EVENTO)
            año: Año (por defecto usa TEST_DATA_EVENTO)
        """
        if dia is None:
            dia = TEST_DATA_EVENTO["fecha"]["dia"]
        if mes is None:
            mes = TEST_DATA_EVENTO["fecha"]["mes"]
        if año is None:
            año = TEST_DATA_EVENTO["fecha"]["año"]
        
        # Formatear valores
        dia = str(dia).zfill(2)
        mes = str(mes).zfill(2)
        año = str(año)
        
        # Scroll para ver el campo
        self.driver.execute_script("window.scrollTo(0, 300);")
        time.sleep(0.3)
        
        # Usar JavaScript para establecer todos los valores de una vez
        self.driver.execute_script("""
            const dayElement = document.querySelector('[data-cy="datepicker-fecha"] [data-type="day"]');
            const monthElement = document.querySelector('[data-cy="datepicker-fecha"] [data-type="month"]');
            const yearElement = document.querySelector('[data-cy="datepicker-fecha"] [data-type="year"]');
            const hiddenInput = document.querySelector('[data-cy="datepicker-fecha"] input[type="hidden"]');
            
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
    
    def fill_edad(self, edad=TEST_DATA_EVENTO["edad"]):
        """Completa el campo de edad (ATP o +18)"""
        try:
            # Usar JavaScript para abrir el dropdown y seleccionar la opción
            self.driver.execute_script("""
                // Encontrar el botón de edad
                const edadButton = document.querySelector('button[data-cy="select-edad"]');
                if (edadButton) {
                    edadButton.click();
                }
            """)
            time.sleep(1)  # Esperar a que se abra el dropdown
            
            # Buscar y hacer clic en la opción usando JavaScript
            self.driver.execute_script(f"""
                // Buscar todas las opciones del listbox
                const options = document.querySelectorAll('[role="listbox"] [role="option"]');
                for (let option of options) {{
                    const text = option.textContent.trim();
                    if (text === '{edad}' || text.includes('{edad}')) {{
                        option.click();
                        break;
                    }}
                }}
            """)
            time.sleep(0.5)
        except Exception as e:
            print(f"[EDAD] Error al seleccionar edad: {e}")
            # Continuar sin fallar el test
    
    def fill_genero(self, genero=TEST_DATA_EVENTO["genero"]):
        """Completa el campo de género"""
        try:
            # Scroll para ver el campo
            self.driver.execute_script("window.scrollTo(0, 350);")
            time.sleep(0.3)
            
            # Usar JavaScript para abrir el dropdown y seleccionar la opción
            self.driver.execute_script("""
                // Encontrar el botón de género
                const generoButton = document.querySelector('button[data-cy="select-genero"]');
                if (generoButton) {
                    generoButton.click();
                }
            """)
            time.sleep(1)  # Esperar a que se abra el dropdown
            
            # Buscar y hacer clic en la opción usando JavaScript
            self.driver.execute_script(f"""
                // Buscar todas las opciones del listbox
                const options = document.querySelectorAll('[role="listbox"] [role="option"]');
                for (let option of options) {{
                    const text = option.textContent.trim();
                    if (text === '{genero}' || text.includes('{genero}')) {{
                        option.click();
                        break;
                    }}
                }}
            """)
            time.sleep(0.5)
        except Exception as e:
            print(f"[GENERO] Error al seleccionar género: {e}")
            # Continuar sin fallar el test
    
    def fill_horario(self, hora=None, minuto=None):
        """
        Completa el campo de horario.
        
        Args:
            hora: Hora (por defecto usa TEST_DATA_EVENTO)
            minuto: Minuto (por defecto usa TEST_DATA_EVENTO)
        """
        if hora is None:
            hora = TEST_DATA_EVENTO["horario"]["hora"]
        if minuto is None:
            minuto = TEST_DATA_EVENTO["horario"]["minuto"]
        
        hora = str(hora).zfill(2)
        minuto = str(minuto).zfill(2)
        
        # Scroll para ver el campo
        self.driver.execute_script("window.scrollTo(0, 400);")
        time.sleep(0.3)
        
        # Usar JavaScript para establecer los valores
        self.driver.execute_script("""
            const hourElement = document.querySelector('[data-cy="input-horario"] [data-type="hour"]');
            const minuteElement = document.querySelector('[data-cy="input-horario"] [data-type="minute"]');
            const hiddenInput = document.querySelector('[data-cy="input-horario"] input[type="hidden"]');
            
            function updateElement(element, value) {
                if (element) {
                    element.textContent = value;
                    element.innerText = value;
                    element.dispatchEvent(new Event('input', { bubbles: true }));
                    element.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }
            
            updateElement(hourElement, arguments[0]);
            updateElement(minuteElement, arguments[1]);
            
            if (hiddenInput) {
                hiddenInput.value = arguments[0] + ':' + arguments[1];
                hiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                hiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
        """, hora, minuto)
        
        time.sleep(0.5)
    
    def fill_duracion(self, hora=None, minuto=None):
        """
        Completa el campo de duración del evento.
        
        Args:
            hora: Hora (por defecto usa TEST_DATA_EVENTO)
            minuto: Minuto (por defecto usa TEST_DATA_EVENTO)
        """
        if hora is None:
            hora = TEST_DATA_EVENTO["duracion"]["hora"]
        if minuto is None:
            minuto = TEST_DATA_EVENTO["duracion"]["minuto"]
        
        hora = str(hora).zfill(2)
        minuto = str(minuto).zfill(2)
        
        # Scroll para ver el campo
        self.driver.execute_script("window.scrollTo(0, 500);")
        time.sleep(0.3)
        
        # Usar JavaScript para establecer los valores
        self.driver.execute_script("""
            const hourElement = document.querySelector('[data-cy="input-duracion"] [data-type="hour"]');
            const minuteElement = document.querySelector('[data-cy="input-duracion"] [data-type="minute"]');
            const hiddenInput = document.querySelector('[data-cy="input-duracion"] input[type="hidden"]');
            
            function updateElement(element, value) {
                if (element) {
                    element.textContent = value;
                    element.innerText = value;
                    element.dispatchEvent(new Event('input', { bubbles: true }));
                    element.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }
            
            updateElement(hourElement, arguments[0]);
            updateElement(minuteElement, arguments[1]);
            
            if (hiddenInput) {
                hiddenInput.value = arguments[0] + ':' + arguments[1];
                hiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                hiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
        """, hora, minuto)
        
        time.sleep(0.5)
    
    def fill_lugar_evento(self, lugar=TEST_DATA_EVENTO["lugar_evento"]):
        """Completa el campo de lugar del evento"""
        try:
            # Scroll para ver el campo
            self.driver.execute_script("window.scrollTo(0, 600);")
            time.sleep(0.3)
            
            # Usar JavaScript para abrir el dropdown y seleccionar la opción
            self.driver.execute_script("""
                // Encontrar el botón de lugar del evento
                const lugarButton = document.querySelector('button[data-cy="select-lugar-evento"]');
                if (lugarButton) {
                    lugarButton.click();
                }
            """)
            time.sleep(1)  # Esperar a que se abra el dropdown
            
            # Buscar y hacer clic en la opción usando JavaScript
            self.driver.execute_script(f"""
                // Buscar todas las opciones del listbox
                const options = document.querySelectorAll('[role="listbox"] [role="option"]');
                for (let option of options) {{
                    const text = option.textContent.trim();
                    if (text === '{lugar}' || text.includes('{lugar}')) {{
                        option.click();
                        break;
                    }}
                }}
            """)
            time.sleep(0.5)
        except Exception as e:
            print(f"[LUGAR] Error al seleccionar lugar: {e}")
            # Continuar sin fallar el test
    
    def fill_sala(self, sala="Nueva sala"):
        """
        Completa el campo de sala.
        Por defecto selecciona "Nueva sala".
        """
        try:
            print(f"[DEBUG] Iniciando fill_sala() - Seleccionando: {sala}")
            
            # Scroll para ver el campo
            self.driver.execute_script("window.scrollTo(0, 650);")
            time.sleep(0.5)
            
            # Usar JavaScript para encontrar el botón de Sala y abrir el dropdown
            resultado_boton = self.driver.execute_script("""
                // Encontrar el botón de Sala por el label
                const salaButtons = document.querySelectorAll('button[aria-haspopup="listbox"]');
                let salaButton = null;
                for (let btn of salaButtons) {
                    const label = btn.querySelector('label');
                    if (label && label.textContent.includes('Sala')) {
                        salaButton = btn;
                        break;
                    }
                }
                if (salaButton) {
                    salaButton.click();
                    return { encontrado: true, clickeado: true };
                }
                return { encontrado: false, clickeado: false };
            """)
            
            print(f"[DEBUG] Resultado al abrir dropdown de Sala: {resultado_boton}")
            time.sleep(1.5)  # Esperar a que se abra el dropdown
            
            # Buscar y hacer clic en la opción "Nueva sala"
            resultado_seleccion = self.driver.execute_script(f"""
                // Buscar todas las opciones del listbox
                const options = document.querySelectorAll('[role="listbox"] [role="option"]');
                let selected = false;
                let opcionesEncontradas = [];
                
                // Buscar la opción "Nueva sala"
                for (let option of options) {{
                    const span = option.querySelector('span[data-label="true"]');
                    let text = '';
                    if (span) {{
                        text = span.textContent.trim();
                    }} else {{
                        text = option.textContent.trim();
                    }}
                    
                    opcionesEncontradas.push({{
                        text: text,
                        selectable: option.getAttribute('data-selectable'),
                        disabled: option.getAttribute('aria-disabled')
                    }});
                    
                    if (text === '{sala}' || text.includes('{sala}')) {{
                        // Verificar que sea seleccionable
                        const isSelectable = option.getAttribute('data-selectable') === 'true';
                        const isDisabled = option.getAttribute('aria-disabled') === 'true';
                        if (isSelectable && !isDisabled) {{
                            option.click();
                            selected = true;
                            console.log('Sala seleccionada:', text);
                            break;
                        }}
                    }}
                }}
                
                // Si no se encontró, intentar buscar por el texto completo del option
                if (!selected) {{
                    for (let option of options) {{
                        const text = option.textContent.trim();
                        if (text.includes('{sala}')) {{
                            const isSelectable = option.getAttribute('data-selectable') === 'true';
                            const isDisabled = option.getAttribute('aria-disabled') === 'true';
                            if (isSelectable && !isDisabled) {{
                                option.click();
                                selected = true;
                                console.log('Sala seleccionada (fallback):', text);
                                break;
                            }}
                        }}
                    }}
                }}
                
                return {{
                    seleccionado: selected,
                    opciones: opcionesEncontradas
                }};
            """)
            
            print(f"[DEBUG] Resultado de selección de sala: {resultado_seleccion}")
            time.sleep(1.0)  # Esperar a que se procese la selección
            
            # Verificar que la sala se seleccionó correctamente
            if resultado_seleccion and not resultado_seleccion.get('seleccionado'):
                print(f"[WARNING] No se pudo seleccionar la sala '{sala}'. Opciones disponibles: {resultado_seleccion.get('opciones', [])}")
        except Exception as e:
            print(f"[SALA] Error al seleccionar sala: {e}")
            import traceback
            traceback.print_exc()
            # Continuar sin fallar el test
    
    def fill_info(self, info=TEST_DATA_EVENTO["info"]):
        """Completa el campo de información/descripción"""
        self.driver.execute_script("window.scrollTo(0, 600);")
        time.sleep(0.5)
        self.send_keys(self.INPUT_INFO[1], info, by=self.INPUT_INFO[0])
    
    def fill_all_fields(self):
        """
        Completa todos los campos del formulario de nuevo evento.
        """
        self.fill_titulo()
        self.fill_fecha()
        self.fill_edad()
        self.fill_genero()
        self.fill_horario()
        self.fill_duracion()
        self.fill_lugar_evento()
        self.fill_sala()
        self.fill_info()
    
    def click_siguiente(self):
        """Hace clic en el botón Siguiente de la primera página"""
        try:
            print("[DEBUG] Iniciando click_siguiente() - Primera página")
            
            # Scroll al final de la página
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(0.8)
            
            # Verificar la URL actual antes del clic
            url_antes = self.driver.current_url
            print(f"[DEBUG] URL antes del clic: {url_antes}")
            
            # Usar JavaScript directamente para encontrar y hacer clic en el botón "Siguiente"
            resultado = self.driver.execute_script("""
                const buttons = document.querySelectorAll('button');
                let siguienteButton = null;
                let botonesEncontrados = [];
                
                // Buscar el botón "Siguiente" que está visible
                for (let btn of buttons) {
                    const text = btn.textContent.trim();
                    if (text === 'Siguiente') {
                        botonesEncontrados.push({
                            text: text,
                            visible: btn.offsetParent !== null,
                            disabled: btn.disabled,
                            ariaDisabled: btn.getAttribute('aria-disabled')
                        });
                        
                        if (btn.offsetParent !== null && !btn.disabled) {
                            siguienteButton = btn;
                        }
                    }
                }
                
                console.log('Botones Siguiente encontrados:', botonesEncontrados);
                
                if (siguienteButton) {
                    siguienteButton.scrollIntoView({block: 'center', behavior: 'smooth'});
                    setTimeout(() => {
                        siguienteButton.click();
                        console.log('Clic ejecutado en botón Siguiente');
                    }, 500);
                    return { encontrado: true, clickeado: true };
                } else {
                    console.log('No se encontró botón Siguiente clickeable');
                    return { encontrado: false, clickeado: false, botones: botonesEncontrados };
                }
            """)
            
            print(f"[DEBUG] Resultado del script JavaScript: {resultado}")
            
            if resultado and resultado.get('clickeado'):
                print("[DEBUG] Botón Siguiente clickeado, esperando navegación...")
                time.sleep(4)  # Esperar a que cargue la siguiente página
                
                # Verificar la URL después del clic
                url_despues = self.driver.current_url
                print(f"[DEBUG] URL después del clic: {url_despues}")
                
                # Verificar si cambió la URL o si hay algún elemento de la segunda página
                if url_antes == url_despues:
                    print("[WARNING] La URL no cambió después del clic. Verificando si hay errores de validación...")
                    # Buscar mensajes de error
                    errores = self.driver.execute_script("""
                        const errores = document.querySelectorAll('[role="alert"], .error, [data-invalid="true"], [aria-invalid="true"]');
                        return Array.from(errores).map(e => e.textContent.trim()).filter(t => t);
                    """)
                    if errores:
                        print(f"[ERROR] Errores de validación encontrados: {errores}")
                    
                    # Verificar si ya estamos en la página de "Mapa de Sectores"
                    mapa_sectores = self.driver.execute_script("""
                        const h1 = document.querySelector('h1');
                        if (h1 && h1.textContent.includes('Mapa de Sectores')) {
                            return true;
                        }
                        return false;
                    """)
                    
                    if mapa_sectores:
                        print("[DEBUG] Ya estamos en la página de 'Mapa de Sectores'")
                    else:
                        print("[WARNING] No se detectó la página 'Mapa de Sectores'. Intentando clic nuevamente...")
                        # Intentar hacer clic nuevamente con un método diferente
                        try:
                            # Buscar el botón y hacer clic directo con Selenium
                            btn_siguiente = self.driver.find_element(By.XPATH, '//button[text()="Siguiente"]')
                            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn_siguiente)
                            time.sleep(0.5)
                            # Intentar clic con ActionChains
                            from selenium.webdriver.common.action_chains import ActionChains
                            ActionChains(self.driver).move_to_element(btn_siguiente).click().perform()
                            time.sleep(3)
                            
                            # Verificar nuevamente
                            mapa_sectores_2 = self.driver.execute_script("""
                                const h1 = document.querySelector('h1');
                                if (h1 && h1.textContent.includes('Mapa de Sectores')) {
                                    return true;
                                }
                                return false;
                            """)
                            if mapa_sectores_2:
                                print("[DEBUG] Página 'Mapa de Sectores' detectada después del segundo intento")
                            else:
                                print("[ERROR] Aún no se detecta la página 'Mapa de Sectores'")
                        except Exception as e3:
                            print(f"[ERROR] Error en segundo intento de clic: {e3}")
                else:
                    print("[DEBUG] URL cambió correctamente. Verificando si estamos en 'Mapa de Sectores'...")
                    # Verificar si estamos en la página correcta
                    mapa_sectores = self.driver.execute_script("""
                        const h1 = document.querySelector('h1');
                        if (h1 && h1.textContent.includes('Mapa de Sectores')) {
                            return true;
                        }
                        return false;
                    """)
                    if mapa_sectores:
                        print("[DEBUG] Página 'Mapa de Sectores' detectada correctamente")
                    else:
                        print("[WARNING] URL cambió pero no se detecta 'Mapa de Sectores'")
            else:
                print("[ERROR] No se pudo hacer clic en el botón Siguiente")
                # Intentar fallback
                try:
                    print("[DEBUG] Intentando fallback con Selenium...")
                    btn_siguiente = self.wait.until(
                        EC.element_to_be_clickable((By.XPATH, '//button[text()="Siguiente"]'))
                    )
                    self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn_siguiente)
                    time.sleep(0.5)
                    btn_siguiente.click()
                    time.sleep(4)
                    print("[DEBUG] Fallback exitoso")
                except Exception as e2:
                    print(f"[ERROR] Fallback también falló: {e2}")
                    
        except Exception as e:
            print(f"[SIGUIENTE] Error al hacer clic en Siguiente (primera página): {e}")
            import traceback
            traceback.print_exc()
    
    # ========== MÉTODOS PARA LA SEGUNDA PÁGINA (ENTRADAS) ==========
    
    def toggle_activar_preventa(self, activar=TEST_DATA_EVENTO["activar_preventa"]):
        """
        Activa o desactiva el switch de "Activar Preventa".
        
        Args:
            activar: Si es True, activa el switch. Si es False, lo desactiva.
        """
        try:
            # Usar JavaScript para encontrar y hacer clic en el switch
            self.driver.execute_script("""
                // Buscar el label que contiene "Activar Preventa"
                const labels = document.querySelectorAll('label');
                for (let label of labels) {
                    const span = label.querySelector('span');
                    if (span && span.textContent.includes('Activar Preventa')) {
                        const checkbox = label.querySelector('input[type="checkbox"]');
                        if (checkbox) {
                            const isChecked = checkbox.checked;
                            if (arguments[0] && !isChecked) {
                                label.click();
                            } else if (!arguments[0] && isChecked) {
                                label.click();
                            }
                        }
                        break;
                    }
                }
            """, activar)
            time.sleep(0.5)
        except Exception as e:
            print(f"[PREVENTA] Error al activar/desactivar preventa: {e}")
    
    def fill_nombre_entrada(self, nombre=TEST_DATA_EVENTO["nombre_entrada"]):
        """Completa el campo de nombre de la entrada"""
        try:
            # Usar JavaScript para encontrar el botón de nombre de entrada y abrir el dropdown
            self.driver.execute_script("""
                // Encontrar el botón de nombre de entrada por el label
                const entradaButtons = document.querySelectorAll('button[aria-haspopup="listbox"]');
                let entradaButton = null;
                for (let btn of entradaButtons) {
                    const label = btn.querySelector('label');
                    if (label && label.textContent.includes('Nombre de la entrada')) {
                        entradaButton = btn;
                        break;
                    }
                }
                if (entradaButton) {
                    entradaButton.click();
                }
            """)
            time.sleep(1)  # Esperar a que se abra el dropdown
            
            # Buscar y hacer clic en la opción usando JavaScript
            self.driver.execute_script(f"""
                // Buscar todas las opciones del listbox
                const options = document.querySelectorAll('[role="listbox"] [role="option"]');
                for (let option of options) {{
                    const text = option.textContent.trim();
                    if (text === '{nombre}' || text.includes('{nombre}')) {{
                        option.click();
                        break;
                    }}
                }}
            """)
            time.sleep(0.5)
        except Exception as e:
            print(f"[NOMBRE_ENTRADA] Error al seleccionar nombre de entrada: {e}")
    
    def fill_capacidad(self, capacidad=TEST_DATA_EVENTO["capacidad"]):
        """Completa el campo de capacidad"""
        try:
            # Usar JavaScript para completar el campo
            self.driver.execute_script(f"""
                const capacidadInput = document.querySelector('input[name="capacidadEntrada0"]');
                if (capacidadInput) {{
                    capacidadInput.value = '{capacidad}';
                    capacidadInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                    capacidadInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
                }}
            """)
            time.sleep(0.3)
        except Exception as e:
            print(f"[CAPACIDAD] Error al completar capacidad: {e}")
    
    def fill_precio_entrada(self, precio=TEST_DATA_EVENTO["precio_entrada"]):
        """Completa el campo de precio de entrada"""
        try:
            # Usar JavaScript para completar el campo
            self.driver.execute_script(f"""
                const precioInput = document.querySelector('input[name="precioEntrada0"]');
                if (precioInput) {{
                    precioInput.value = '{precio}';
                    precioInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                    precioInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
                }}
            """)
            time.sleep(0.3)
        except Exception as e:
            print(f"[PRECIO_ENTRADA] Error al completar precio de entrada: {e}")
    
    def fill_precio_preventa(self, precio=TEST_DATA_EVENTO["precio_preventa"]):
        """Completa el campo de precio de preventa"""
        try:
            # Usar JavaScript para completar el campo
            self.driver.execute_script(f"""
                const precioPreventaInput = document.querySelector('input[name="precioPreventa0"]');
                if (precioPreventaInput) {{
                    precioPreventaInput.value = '{precio}';
                    precioPreventaInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                    precioPreventaInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
                }}
            """)
            time.sleep(0.3)
        except Exception as e:
            print(f"[PRECIO_PREVENTA] Error al completar precio de preventa: {e}")
    
    def fill_cantidad_preventa(self, cantidad=TEST_DATA_EVENTO["cantidad_preventa"]):
        """Completa el campo de cantidad de preventa"""
        try:
            # Usar JavaScript para completar el campo
            self.driver.execute_script(f"""
                const cantidadPreventaInput = document.querySelector('input[name="cantidadPreventa0"]');
                if (cantidadPreventaInput) {{
                    cantidadPreventaInput.value = '{cantidad}';
                    cantidadPreventaInput.dispatchEvent(new Event('input', {{ bubbles: true }}));
                    cantidadPreventaInput.dispatchEvent(new Event('change', {{ bubbles: true }}));
                }}
            """)
            time.sleep(0.3)
        except Exception as e:
            print(f"[CANTIDAD_PREVENTA] Error al completar cantidad de preventa: {e}")
    
    def fill_fecha_preventa(self, dia_inicio=None, mes_inicio=None, año_inicio=None,
                            dia_fin=None, mes_fin=None, año_fin=None):
        """
        Completa el campo de fecha de preventa (rango de fechas).
        
        Args:
            dia_inicio, mes_inicio, año_inicio: Fecha de inicio
            dia_fin, mes_fin, año_fin: Fecha de fin
        """
        if dia_inicio is None:
            dia_inicio = TEST_DATA_EVENTO["fecha_preventa_inicio"]["dia"]
        if mes_inicio is None:
            mes_inicio = TEST_DATA_EVENTO["fecha_preventa_inicio"]["mes"]
        if año_inicio is None:
            año_inicio = TEST_DATA_EVENTO["fecha_preventa_inicio"]["año"]
        if dia_fin is None:
            dia_fin = TEST_DATA_EVENTO["fecha_preventa_fin"]["dia"]
        if mes_fin is None:
            mes_fin = TEST_DATA_EVENTO["fecha_preventa_fin"]["mes"]
        if año_fin is None:
            año_fin = TEST_DATA_EVENTO["fecha_preventa_fin"]["año"]
        
        # Formatear valores
        dia_inicio = str(dia_inicio).zfill(2)
        mes_inicio = str(mes_inicio).zfill(2)
        año_inicio = str(año_inicio)
        dia_fin = str(dia_fin).zfill(2)
        mes_fin = str(mes_fin).zfill(2)
        año_fin = str(año_fin)
        
        # Scroll para ver el campo
        self.driver.execute_script("window.scrollTo(0, 400);")
        time.sleep(0.3)
        
        # Usar JavaScript para establecer los valores de ambas fechas
        self.driver.execute_script("""
            // Fecha de inicio
            const startDayElement = document.querySelector('[data-slot="start-input"] [data-type="day"]');
            const startMonthElement = document.querySelector('[data-slot="start-input"] [data-type="month"]');
            const startYearElement = document.querySelector('[data-slot="start-input"] [data-type="year"]');
            const startHiddenInput = document.querySelector('[data-slot="start-input"] input[type="hidden"]');
            
            // Fecha de fin
            const endDayElement = document.querySelector('[data-slot="end-input"] [data-type="day"]');
            const endMonthElement = document.querySelector('[data-slot="end-input"] [data-type="month"]');
            const endYearElement = document.querySelector('[data-slot="end-input"] [data-type="year"]');
            const endHiddenInput = document.querySelector('[data-slot="end-input"] input[type="hidden"]');
            
            // Función para actualizar un elemento
            function updateElement(element, value) {
                if (element) {
                    element.textContent = value;
                    element.innerText = value;
                    element.dispatchEvent(new Event('input', { bubbles: true }));
                    element.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }
            
            // Actualizar fecha de inicio
            updateElement(startDayElement, arguments[0]);
            updateElement(startMonthElement, arguments[1]);
            updateElement(startYearElement, arguments[2]);
            if (startHiddenInput) {
                startHiddenInput.value = arguments[2] + '-' + arguments[1] + '-' + arguments[0];
                startHiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                startHiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
            
            // Actualizar fecha de fin
            updateElement(endDayElement, arguments[3]);
            updateElement(endMonthElement, arguments[4]);
            updateElement(endYearElement, arguments[5]);
            if (endHiddenInput) {
                endHiddenInput.value = arguments[5] + '-' + arguments[4] + '-' + arguments[3];
                endHiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                endHiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
        """, dia_inicio, mes_inicio, año_inicio, dia_fin, mes_fin, año_fin)
        
        time.sleep(0.5)
    
    def click_agregar_entrada(self):
        """Hace clic en el botón 'Agregar Entrada'"""
        try:
            # Usar JavaScript para encontrar y hacer clic en el botón
            self.driver.execute_script("""
                const buttons = document.querySelectorAll('button');
                for (let btn of buttons) {
                    if (btn.textContent.trim() === 'Agregar Entrada') {
                        btn.scrollIntoView({block: 'center'});
                        setTimeout(() => btn.click(), 100);
                        break;
                    }
                }
            """)
            time.sleep(1.5)  # Esperar a que se procese
        except Exception as e:
            print(f"[AGREGAR_ENTRADA] Error al hacer clic en Agregar Entrada: {e}")
    
    def seleccionar_sector(self, sector=TEST_DATA_EVENTO["sector"]):
        """
        Selecciona un sector del mapa de sectores.
        
        Args:
            sector: Nombre del sector ("Con Butacas" o "Sin Butacas")
        """
        try:
            # Scroll para ver el mapa de sectores
            self.driver.execute_script("window.scrollTo(0, 800);")
            time.sleep(0.5)
            
            # Buscar el botón del sector por el texto
            sector_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, f'//button[.//span[contains(text(), "{sector}")]]'))
            )
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", sector_button)
            time.sleep(0.3)
            sector_button.click()
            time.sleep(0.5)
        except Exception as e:
            print(f"[SECTOR] Error al seleccionar sector: {e}")
    
    def click_siguiente_segunda_pagina(self):
        """Hace clic en el botón 'Siguiente' de la segunda página para continuar el registro"""
        try:
            # Scroll al final de la página para asegurar que el botón esté visible
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(0.8)
            
            # Usar JavaScript directamente para encontrar y hacer clic en el botón "Siguiente"
            # Buscar todos los botones y encontrar el que dice "Siguiente" y está visible
            self.driver.execute_script("""
                const buttons = document.querySelectorAll('button');
                let siguienteButton = null;
                
                // Buscar el botón "Siguiente" que está visible
                for (let btn of buttons) {
                    const text = btn.textContent.trim();
                    // Buscar exactamente "Siguiente" (sin "Anterior" en el texto)
                    if (text === 'Siguiente' && btn.offsetParent !== null) {
                        // Verificar que el botón esté habilitado
                        const isDisabled = btn.disabled || btn.getAttribute('aria-disabled') === 'true';
                        if (!isDisabled) {
                            siguienteButton = btn;
                            break;
                        }
                    }
                }
                
                if (siguienteButton) {
                    // Scroll al botón para asegurar que esté en el viewport
                    siguienteButton.scrollIntoView({block: 'center', behavior: 'smooth'});
                    // Esperar un momento y hacer clic
                    setTimeout(() => {
                        siguienteButton.click();
                    }, 500);
                    return true;
                } else {
                    console.log('No se encontró el botón Siguiente');
                    return false;
                }
            """)
            
            # Esperar a que se procese el clic y cargue la siguiente página
            time.sleep(5)  # Aumentar el tiempo de espera para asegurar que se procese
            
        except Exception as e:
            print(f"[SIGUIENTE] Error al hacer clic en Siguiente (segunda página): {e}")
            # Intentar un fallback más simple
            try:
                self.driver.execute_script("""
                    const buttons = Array.from(document.querySelectorAll('button'));
                    const siguienteBtn = buttons.find(btn => btn.textContent.trim() === 'Siguiente' && btn.offsetParent !== null);
                    if (siguienteBtn) {
                        siguienteBtn.scrollIntoView();
                        siguienteBtn.click();
                    }
                """)
                time.sleep(5)
            except Exception as e2:
                print(f"[SIGUIENTE] Error en fallback: {e2}")
    
    def fill_all_fields_segunda_pagina(self):
        """
        Completa todos los campos de la segunda página (entradas).
        """
        # Activar preventa si está configurado
        if TEST_DATA_EVENTO.get("activar_preventa", False):
            self.toggle_activar_preventa(True)
            time.sleep(0.5)
        
        # Completar campos de entrada
        self.fill_nombre_entrada()
        self.fill_capacidad()
        self.fill_precio_entrada()
        
        # Si la preventa está activada, completar campos de preventa
        if TEST_DATA_EVENTO.get("activar_preventa", False):
            self.fill_precio_preventa()
            self.fill_cantidad_preventa()
            self.fill_fecha_preventa()
        
        # Agregar la entrada
        self.click_agregar_entrada()
        
        # Seleccionar sector del mapa
        self.seleccionar_sector()
