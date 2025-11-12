# Documentación del Proyecto - Automatización de Tests con Selenium

## 📁 Estructura de Carpetas del Proyecto

```
Paulona/
│
├── tests/                          # 📝 Tests automatizados
│   ├── __init__.py                 # Hace que 'tests' sea un paquete Python
│   ├── conftest.py                 # Configuración de pytest (fixtures, setup)
│   ├── test_home_ticketazo.py      # Test para la página principal
│   ├── test_registro_ticketazo.py  # Test para el formulario de registro
│   └── test_ticketazo_playwright.py # Test usando Playwright (alternativa)
│
├── pages/                          # 🎯 Page Object Model (POM)
│   ├── __init__.py                 # Hace que 'pages' sea un paquete Python
│   ├── base_page.py               # Clase base con métodos comunes
│   ├── home_page.py               # Page Object para la página principal
│   └── registro_page.py            # Page Object para el formulario de registro
│
├── utils/                          # 🛠️ Utilidades y helpers
│   ├── __init__.py                 # Hace que 'utils' sea un paquete Python
│   ├── driver_manager.py          # Gestión del WebDriver (Chrome, etc.)
│   ├── screenshot_utils.py        # Funciones para tomar screenshots
│   └── wait_utils.py               # Funciones de espera personalizadas
│
├── config/                         # ⚙️ Configuración del proyecto
│   ├── __init__.py                 # Hace que 'config' sea un paquete Python
│   └── settings.py                # URLs, rutas, datos de prueba, etc.
│
├── screenshots/                    # 📸 Capturas de pantalla de los tests
│   └── *.png                       # Screenshots automáticos de cada test
│
├── reports/                        # 📊 Reportes de tests
│   └── *.html                      # Reportes HTML generados por pytest-html
│
├── logs/                           # 📋 Logs del proyecto
│   └── *.log                       # Archivos de log (si se implementan)
│
├── requirements.txt                # 📦 Dependencias del proyecto
├── pytest.ini                      # 🔧 Configuración de pytest
├── README.md                       # 📖 Documentación principal
└── .gitignore                      # 🚫 Archivos ignorados por Git
```

### Explicación de cada carpeta:

#### 📝 `tests/`
Contiene todos los tests automatizados. Cada archivo `test_*.py` es un conjunto de casos de prueba.

#### 🎯 `pages/`
Implementa el **Page Object Model (POM)**, un patrón de diseño que:
- Separa la lógica de los tests de la lógica de interacción con la página
- Facilita el mantenimiento: si cambia un elemento HTML, solo se actualiza en un lugar
- Hace los tests más legibles y reutilizables

#### 🛠️ `utils/`
Funciones auxiliares reutilizables:
- `driver_manager.py`: Crea y configura el navegador
- `screenshot_utils.py`: Toma screenshots automáticos
- `wait_utils.py`: Esperas personalizadas para elementos

#### ⚙️ `config/`
Configuración centralizada:
- URLs de las páginas
- Datos de prueba por defecto
- Rutas de archivos

---

## 🧩 ¿Qué es el Page Object Model (POM)?

El **Page Object Model** es un patrón de diseño que organiza el código de automatización de la siguiente manera:

### ❌ **SIN POM (Mal ejemplo):**
```python
# Todo mezclado en el test
def test_registro():
    driver.find_element(By.ID, "nombres").send_keys("Juan")
    driver.find_element(By.ID, "apellido").send_keys("Pérez")
    driver.find_element(By.ID, "email").send_keys("juan@test.com")
    # ... más código mezclado
```

**Problemas:**
- Si cambia el ID del campo, hay que buscar y cambiar en todos los tests
- El código del test es difícil de leer
- No se puede reutilizar

### ✅ **CON POM (Buen ejemplo):**
```python
# En registro_page.py (Page Object)
def fill_nombres(self, nombres):
    self.send_keys(self.INPUT_NOMBRES[1], nombres, by=self.INPUT_NOMBRES[0])

# En test_registro_ticketazo.py (Test)
def test_registro():
    registro_page.fill_nombres("Juan")
    registro_page.fill_apellido("Pérez")
    registro_page.fill_email("juan@test.com")
```

**Ventajas:**
- Si cambia el selector, solo se actualiza en `registro_page.py`
- El test es legible: se entiende qué hace cada línea
- Se puede reutilizar en múltiples tests

---

## 📄 Explicación de `registro_page.py`

Este archivo implementa el **Page Object** para la página de registro. Es como una "interfaz" entre el test y la página web.

### Estructura del archivo:

#### 1. **Locators (Localizadores)** - Líneas 18-35
```python
INPUT_NOMBRES = (By.CSS_SELECTOR, 'input[data-cy="input-nombres"]')
INPUT_APELLIDO = (By.CSS_SELECTOR, 'input[data-cy="input-apellido"]')
BTN_REGISTRARSE = (By.CSS_SELECTOR, 'button[data-cy="btn-registrarse"]')
```

**¿Qué son?**
- Son "direcciones" para encontrar elementos en la página web
- Se guardan en variables para reutilizarlos
- Si cambia el selector HTML, solo se cambia aquí

**Ejemplo:**
- `INPUT_NOMBRES` busca: `<input data-cy="input-nombres">`
- `BTN_REGISTRARSE` busca: `<button data-cy="btn-registrarse">`

#### 2. **Método `__init__`** - Líneas 37-45
```python
def __init__(self, driver):
    super().__init__(driver)
    self.url = REGISTRO_URL
```

**¿Qué hace?**
- Inicializa la página con el driver (navegador)
- Guarda la URL de la página de registro
- Hereda métodos de `BasePage` (como `find_element`, `click_element`)

#### 3. **Método `navigate()`** - Líneas 47-54
```python
def navigate(self):
    self.navigate_to(self.url)
    self.wait.until(EC.presence_of_element_located(self.FORM))
    time.sleep(2)
```

**¿Qué hace?**
- Navega a la página de registro
- Espera a que el formulario esté visible
- Espera 2 segundos para que carguen recursos

#### 4. **Métodos para llenar campos** - Líneas 56-88
```python
def fill_nombres(self, nombres=TEST_DATA["nombres"]):
    self.send_keys(self.INPUT_NOMBRES[1], nombres, by=self.INPUT_NOMBRES[0])
```

**¿Qué hace?**
- Cada método llena un campo específico del formulario
- Usa valores por defecto de `TEST_DATA` si no se pasa un valor
- `send_keys()` es un método heredado de `BasePage` que escribe texto

**Ejemplo de uso:**
```python
registro_page.fill_nombres("Juan")  # Escribe "Juan" en el campo nombres
registro_page.fill_nombres()        # Usa el valor por defecto
```

#### 5. **Método `fill_fecha_nacimiento()`** - Líneas 90-110
```python
def fill_fecha_nacimiento(self, dia=None, mes=None, año=None, usar_calendario=False):
    if usar_calendario:
        self._fill_fecha_con_calendario(dia, mes, año)
    else:
        self._fill_fecha_con_data_type(dia, mes, año)
```

**¿Qué hace?**
- Tiene dos formas de completar la fecha:
  - **Método rápido** (`usar_calendario=False`): Escribe directamente en los campos
  - **Método visual** (`usar_calendario=True`): Abre el calendario y selecciona la fecha

**¿Por qué dos métodos?**
- El método rápido es más rápido y confiable
- El método del calendario simula mejor la interacción del usuario

#### 6. **Método `fill_all_fields()`** - Líneas 248-265
```python
def fill_all_fields(self, email):
    self.fill_nombres()
    self.fill_apellido()
    self.fill_telefono()
    # ... más campos
```

**¿Qué hace?**
- Llena todos los campos del formulario de una vez
- Es un "atajo" para no tener que llamar cada método individualmente
- Recibe el email como parámetro porque debe ser único

#### 7. **Método `click_registrarse()`** - Líneas 267-269
```python
def click_registrarse(self):
    self.click_element(self.BTN_REGISTRARSE[1], by=self.BTN_REGISTRARSE[0])
```

**¿Qué hace?**
- Hace clic en el botón "Registrarse"
- Usa el locator `BTN_REGISTRARSE` definido arriba

---

## 🧪 Explicación de `test_registro_ticketazo.py`

Este archivo contiene el **test automatizado** que verifica que el formulario de registro funciona correctamente.

### Estructura del archivo:

#### 1. **Imports** - Líneas 5-9
```python
import pytest
import time
from datetime import datetime
from pages.registro_page import RegistroPage
from utils.screenshot_utils import take_screenshot
```

**¿Qué hace?**
- Importa las librerías necesarias
- `pytest`: Framework de testing
- `RegistroPage`: El Page Object que creamos
- `take_screenshot`: Función para capturar pantallas

#### 2. **Función del test** - Líneas 12-61
```python
def test_registro_usuario_ticketazo(driver):
```

**¿Qué es `driver`?**
- Es un **fixture** de pytest (definido en `conftest.py`)
- Representa el navegador (Chrome) que se abre automáticamente
- Se pasa automáticamente al test

#### 3. **Paso 1: Navegar a la página** - Líneas 19-23
```python
registro_page = RegistroPage(driver)
registro_page.navigate()
take_screenshot(driver, "registro_01_pagina_cargada")
```

**¿Qué hace?**
- Crea una instancia del Page Object
- Navega a la página de registro
- Toma un screenshot para documentar el estado inicial

#### 4. **Paso 2: Completar el formulario** - Líneas 25-46
```python
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
email = f"test_{timestamp}@example.com"
registro_page.fill_all_fields(email)
```

**¿Qué hace?**
- Genera un email único usando la fecha/hora actual
- Llena todos los campos del formulario usando el método `fill_all_fields()`
- Imprime mensajes de confirmación para cada campo

**¿Por qué un email único?**
- Para evitar errores si el email ya existe en la base de datos
- Cada ejecución del test crea un usuario diferente

#### 5. **Paso 3: Enviar el formulario** - Líneas 48-56
```python
registro_page.click_registrarse()
time.sleep(4)
take_screenshot(driver, "registro_03_despues_enviar")
```

**¿Qué hace?**
- Hace clic en el botón "Registrarse"
- Espera 4 segundos para que el servidor procese la solicitud
- Toma un screenshot del resultado

---

## 🔄 Flujo completo del test

```
1. Se abre el navegador (Chrome) automáticamente
   ↓
2. Se crea el Page Object (RegistroPage)
   ↓
3. Se navega a la página de registro
   ↓
4. Se toma screenshot inicial
   ↓
5. Se completa el formulario campo por campo
   - Nombres
   - Apellido
   - Teléfono
   - DNI
   - Provincia
   - Localidad
   - Fecha de nacimiento
   - Email
   - Confirmar Email
   - Contraseña
   - Repetir Contraseña
   ↓
6. Se toma screenshot del formulario completado
   ↓
7. Se hace clic en "Registrarse"
   ↓
8. Se espera 4 segundos
   ↓
9. Se toma screenshot final
   ↓
10. El navegador se cierra automáticamente
```

---

## 💡 Conceptos clave

### **Page Object Model (POM)**
- **Separación de responsabilidades**: Los tests solo dicen "qué hacer", los Page Objects dicen "cómo hacerlo"
- **Mantenibilidad**: Si cambia la página web, solo se actualiza el Page Object
- **Reutilización**: Un Page Object puede usarse en múltiples tests

### **Fixtures de pytest**
- Son funciones que se ejecutan antes/después de los tests
- `driver` es un fixture que abre y cierra el navegador automáticamente
- Se definen en `conftest.py`

### **Locators**
- Son "direcciones" para encontrar elementos HTML
- Se usan selectores CSS o XPath
- Se guardan en constantes para reutilizarlos

### **Screenshots**
- Se toman en momentos clave del test
- Ayudan a debuggear si algo falla
- Se guardan en la carpeta `screenshots/`

---

## 🎯 Resumen

**`registro_page.py`** = "Cómo interactuar con la página de registro"
- Define dónde están los elementos (locators)
- Define cómo llenar cada campo (métodos)
- Oculta la complejidad de Selenium

**`test_registro_ticketazo.py`** = "Qué verificar en el test de registro"
- Usa el Page Object para interactuar con la página
- Define los pasos del test
- Toma screenshots para documentar

**Ventaja principal**: Si cambia la página web, solo actualizas `registro_page.py`, no todos los tests.

---

## 📚 Recursos adicionales

- **Page Object Model**: Patrón de diseño estándar en automatización
- **pytest**: Framework de testing para Python
- **Selenium**: Herramienta para automatizar navegadores
- **CSS Selectors**: Forma de encontrar elementos HTML

---

¿Tienes alguna pregunta sobre la estructura o el funcionamiento? ¡Pregúntame!


