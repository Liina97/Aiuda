# Proyecto de Automatización QA - Selenium con Python

Este repositorio contiene tests de automatización usando **Selenium WebDriver** con **Python** para pruebas de interfaz de usuario.

## 📋 Tabla de Contenidos

- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Cómo Usar Selenium con Python](#cómo-usar-selenium-con-python)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Ejecutar Tests](#ejecutar-tests)
- [🎨 Reportes Visuales](#-reportes-visuales) ⭐ NUEVO
- [Conceptos Clave de Selenium](#conceptos-clave-de-selenium)

## 🔧 Requisitos Previos

- **Python 3.8+** instalado
- **Google Chrome** instalado (o el navegador que desees usar)
- **pip** (gestor de paquetes de Python)

## 📦 Instalación

1. **Clonar o descargar el repositorio**

2. **Crear un entorno virtual (recomendado):**
```bash
python -m venv venv

# En Windows:
venv\Scripts\activate

# En Linux/Mac:
source venv/bin/activate
```

3. **Instalar las dependencias:**
```bash
pip install -r requirements.txt
```

Las dependencias incluyen:
- `selenium`: Framework de automatización web
- `pytest`: Framework de testing
- `webdriver-manager`: Gestión automática de drivers del navegador

## 🐍 Cómo Usar Selenium con Python

### 1. Importar Selenium

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
```

### 2. Inicializar el Driver

**Opción A: Usando webdriver-manager (Recomendado)**
```python
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
```

**Opción B: Driver manual**
```python
driver = webdriver.Chrome()  # Requiere tener ChromeDriver en PATH
```

### 3. Navegar a una Página

```python
driver.get("https://www.ejemplo.com")
```

### 4. Localizar Elementos

Selenium ofrece múltiples estrategias para encontrar elementos:

```python
# Por ID
elemento = driver.find_element(By.ID, "mi-id")

# Por nombre
elemento = driver.find_element(By.NAME, "mi-nombre")

# Por clase CSS
elemento = driver.find_element(By.CLASS_NAME, "mi-clase")

# Por selector CSS
elemento = driver.find_element(By.CSS_SELECTOR, "#mi-id .mi-clase")

# Por XPath
elemento = driver.find_element(By.XPATH, "//div[@id='mi-id']")

# Por texto del enlace
elemento = driver.find_element(By.LINK_TEXT, "Mi Enlace")

# Por texto parcial del enlace
elemento = driver.find_element(By.PARTIAL_LINK_TEXT, "Enlace")
```

**Para múltiples elementos:**
```python
elementos = driver.find_elements(By.CLASS_NAME, "mi-clase")
```

### 5. Interactuar con Elementos

```python
# Escribir en un campo de texto
campo = driver.find_element(By.ID, "usuario")
campo.send_keys("mi_usuario")

# Hacer clic
boton = driver.find_element(By.ID, "enviar")
boton.click()

# Limpiar un campo
campo.clear()

# Obtener texto
texto = elemento.text

# Obtener atributos
valor = elemento.get_attribute("href")
```

### 6. Esperas (Waits)

**Espera implícita:**
```python
driver.implicitly_wait(10)  # Espera hasta 10 segundos
```

**Espera explícita (Recomendado):**
```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 10)
elemento = wait.until(EC.presence_of_element_located((By.ID, "mi-elemento")))
```

**Condiciones comunes:**
```python
# Elemento presente en el DOM
EC.presence_of_element_located((By.ID, "id"))

# Elemento visible
EC.visibility_of_element_located((By.ID, "id"))

# Elemento clickeable
EC.element_to_be_clickable((By.ID, "id"))

# Texto presente en elemento
EC.text_to_be_present_in_element((By.ID, "id"), "texto")
```

### 7. Manejo de Ventanas y Pestañas

```python
# Obtener el handle de la ventana actual
ventana_actual = driver.current_window_handle

# Obtener todas las ventanas
ventanas = driver.window_handles

# Cambiar a otra ventana
driver.switch_to.window(ventanas[1])

# Cerrar ventana actual
driver.close()

# Volver a la ventana original
driver.switch_to.window(ventana_actual)
```

### 8. Manejo de Alertas

```python
# Esperar y aceptar alerta
alert = driver.switch_to.alert
alert.accept()

# Cancelar alerta
alert.dismiss()

# Obtener texto de alerta
texto = alert.text

# Escribir en prompt
alert.send_keys("texto")
alert.accept()
```

### 9. JavaScript

```python
# Ejecutar JavaScript
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

# Ejecutar JavaScript con argumentos
elemento = driver.find_element(By.ID, "mi-id")
driver.execute_script("arguments[0].scrollIntoView();", elemento)
```

### 10. Capturas de Pantalla

```python
# Capturar pantalla completa
driver.save_screenshot("screenshot.png")

# Capturar solo un elemento
elemento = driver.find_element(By.ID, "mi-id")
elemento.screenshot("elemento.png")
```

### 11. Cerrar el Navegador

```python
driver.quit()  # Cierra todas las ventanas y termina la sesión
# o
driver.close()  # Cierra solo la ventana actual
```

## 📁 Estructura del Proyecto

```
Paulona/
│
├── tests/                         # 📂 Todos los tests
│   ├── __init__.py
│   ├── conftest.py               # Fixtures globales de pytest
│   ├── test_home_ticketazo.py    # Test de la página principal
│   ├── test_registro_ticketazo.py # Test de registro
│   └── test_ticketazo_playwright.py # Test con Playwright
│
├── pages/                         # 📂 Page Object Model (POM)
│   ├── __init__.py
│   ├── base_page.py              # Clase base para todas las páginas
│   ├── home_page.py              # Page Object de la home
│   └── registro_page.py          # Page Object del formulario de registro
│
├── utils/                         # 📂 Utilidades y helpers
│   ├── __init__.py
│   ├── driver_manager.py         # Gestión de drivers
│   ├── wait_utils.py             # Utilidades de esperas
│   └── screenshot_utils.py       # Utilidades de screenshots
│
├── config/                        # 📂 Configuraciones
│   ├── __init__.py
│   └── settings.py               # Configuraciones del proyecto
│
├── reports/                       # 📂 Reportes generados
├── screenshots/                   # 📂 Screenshots automáticos
├── logs/                          # 📂 Logs de ejecución
│
├── .gitignore                     # Archivos a ignorar en git
├── pytest.ini                     # Configuración de pytest
├── requirements.txt               # Dependencias del proyecto
├── README.md                      # Documentación principal
├── EJECUTAR_TESTS.md             # Guía de ejecución
├── VISUAL_REPORTING.md           # Guía de reportes visuales
└── ESTRUCTURA_PROYECTO.md        # Documentación de estructura
```

## 🚀 Ejecutar Tests

### Ejecutar un test específico:
```bash
# Test de la página principal
pytest tests/test_home_ticketazo.py -v -s

# Test del formulario de registro
pytest tests/test_registro_ticketazo.py -v -s

# Test con Playwright
pytest tests/test_ticketazo_playwright.py -v -s
```

### Ejecutar todos los tests:
```bash
pytest -v -s
```

### Ejecutar desde Python directamente:
```bash
python -m pytest tests/test_home_ticketazo.py -v -s
python -m pytest tests/test_registro_ticketazo.py -v -s
```

### Ejecutar con reportes HTML:
```bash
pytest --html=report.html --self-contained-html -v
```

### Ejecutar en modo headless (sin ventana):
Edita el archivo de test y descomenta la línea:
```python
chrome_options.add_argument('--headless')
```

### Opciones útiles:
```bash
# Ver salida detallada (incluye prints)
pytest -v -s

# Detenerse en el primer fallo
pytest -x

# Ejecutar tests que contengan una palabra
pytest -k "registro" -v

# Ver más información de errores
pytest --tb=long
```

**📖 Para más detalles sobre ejecución de tests, consulta [EJECUTAR_TESTS.md](EJECUTAR_TESTS.md)**

## 🎨 Reportes Visuales

¿Quieres ver tus tests de forma más visual, como en Playwright o Cypress? Tenemos varias opciones:

### ⭐ Opción 1: Playwright UI Mode (Más Visual)

Playwright tiene un modo UI interactivo similar a Cypress Test Runner:

```bash
# Instalar Playwright
pip install playwright pytest-playwright
playwright install chromium

# Ejecutar en modo UI visual
playwright ui
```

Esto abre una interfaz visual donde puedes ver los tests ejecutándose paso a paso en tiempo real.

**Ver guía completa:** [VISUAL_REPORTING.md](VISUAL_REPORTING.md)

### ⭐ Opción 2: Allure Framework (Reportes Profesionales)

Genera reportes HTML detallados con gráficos y screenshots:

```bash
# Ejecutar tests
pytest --alluredir=allure-results

# Ver reporte interactivo
allure serve allure-results
```

### Opción 3: pytest-html (Rápido y Simple)

```bash
pytest --html=report.html --self-contained-html
```

### Screenshots Automáticos

Los tests toman screenshots automáticamente en cada paso. Se guardan en `screenshots/`:
- `01_pagina_inicial_TIMESTAMP.png`
- `02_pagina_cargada_TIMESTAMP.png`
- `03_verificacion_exitosa_TIMESTAMP.png`

**📖 Para más detalles sobre todas las opciones visuales, consulta [VISUAL_REPORTING.md](VISUAL_REPORTING.md)**

## 🎯 Conceptos Clave de Selenium

### Page Object Model (POM)
Patrón de diseño recomendado para organizar tests:

```python
class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.buscar_input = (By.ID, "buscar")
        self.buscar_boton = (By.ID, "btn-buscar")
    
    def buscar(self, texto):
        self.driver.find_element(*self.buscar_input).send_keys(texto)
        self.driver.find_element(*self.buscar_boton).click()
```

### Fixtures de Pytest
Para reutilizar código entre tests:

```python
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()
```

### Buenas Prácticas

1. **Siempre usar esperas explícitas** en lugar de `time.sleep()`
2. **Usar Page Object Model** para mantener los tests mantenibles
3. **Usar fixtures** para setup y teardown
4. **Manejar excepciones** apropiadamente
5. **Tomar screenshots** cuando los tests fallan
6. **Usar webdriver-manager** para gestión automática de drivers
7. **Cerrar el driver** siempre en un bloque `finally` o usando fixtures

## 📝 Ejemplo Completo

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

# Inicializar driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    # Navegar
    driver.get("https://www.ejemplo.com")
    
    # Esperar y encontrar elemento
    wait = WebDriverWait(driver, 10)
    boton = wait.until(EC.element_to_be_clickable((By.ID, "mi-boton")))
    
    # Interactuar
    boton.click()
    
    # Verificar
    assert "éxito" in driver.page_source
    
finally:
    driver.quit()
```

## 🐛 Troubleshooting

### Error: "ChromeDriver executable needs to be in PATH"
**Solución:** Usa `webdriver-manager` que ya está incluido en el proyecto.

### Error: "Element not found"
**Solución:** Aumenta el tiempo de espera o verifica el selector.

### Tests muy lentos
**Solución:** Usa esperas explícitas en lugar de `time.sleep()`.

## 📚 Recursos Adicionales

- [Documentación oficial de Selenium](https://www.selenium.dev/documentation/)
- [Documentación de Selenium Python](https://selenium-python.readthedocs.io/)
- [Documentación de Pytest](https://docs.pytest.org/)
- [WebDriver Manager](https://github.com/SergeyPirogov/webdriver_manager)

## 👤 Autor

QA Automation Engineer

---

**Nota:** Este proyecto usa Selenium WebDriver con Python. Si necesitas WebDriverIO específicamente, tendrías que usar JavaScript/TypeScript, ya que WebDriverIO es un framework para Node.js.

