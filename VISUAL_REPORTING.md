# 🎨 Guía de Reportes Visuales para Tests

Esta guía explica las diferentes opciones para hacer tus tests más visuales, similar a Playwright UI Mode o Cypress Test Runner.

## 📊 Opciones Disponibles

### 1. **Playwright con UI Mode** ⭐ (Más Visual)

Playwright para Python tiene un modo UI interactivo similar a Playwright JS y Cypress.

#### Instalación:
```bash
pip install playwright pytest-playwright
playwright install chromium
```

#### Ejecutar en Modo UI Visual:
```bash
# Modo UI interactivo (similar a Cypress)
playwright ui

# O ejecutar tests normalmente
pytest test_ticketazo_playwright.py -v -s
```

**Ventajas:**
- ✅ Interfaz visual interactiva
- ✅ Puedes ver los tests ejecutándose en tiempo real
- ✅ Time travel (ver cada paso del test)
- ✅ Screenshots automáticos
- ✅ Video recording opcional
- ✅ Inspector de elementos integrado

### 2. **Allure Framework** ⭐ (Reportes Profesionales)

Allure genera reportes HTML muy detallados con gráficos, timelines, y screenshots.

#### Instalación:
```bash
pip install allure-pytest
```

#### Ejecutar tests con Allure:
```bash
# Ejecutar tests y generar datos de Allure
pytest test_home_ticketazo.py --alluredir=allure-results

# Generar y abrir reporte HTML
allure serve allure-results

# O generar reporte estático
allure generate allure-results -o allure-report --clean
```

**Ventajas:**
- ✅ Reportes HTML profesionales
- ✅ Gráficos y estadísticas
- ✅ Timeline de ejecución
- ✅ Screenshots automáticos en fallos
- ✅ Historial de ejecuciones
- ✅ Integración con CI/CD

#### Configurar Allure en pytest.ini:
```ini
[pytest]
addopts = 
    --alluredir=allure-results
    --clean-alluredir
```

### 3. **pytest-html** (Reportes HTML Simples)

Genera reportes HTML simples y rápidos.

#### Ejecutar:
```bash
pytest test_home_ticketazo.py --html=report.html --self-contained-html
```

Luego abre `report.html` en tu navegador.

**Ventajas:**
- ✅ Fácil de usar
- ✅ No requiere instalación adicional
- ✅ Reporte HTML autocontenido
- ✅ Incluye screenshots si los agregas

### 4. **Screenshots Automáticos**

Los tests ya están configurados para tomar screenshots automáticamente en cada paso importante.

Los screenshots se guardan en la carpeta `screenshots/`:
- `01_pagina_inicial_TIMESTAMP.png`
- `02_pagina_cargada_TIMESTAMP.png`
- `03_verificacion_exitosa_TIMESTAMP.png`
- `final_TIMESTAMP.png` (al finalizar)

### 5. **Ver el Navegador en Tiempo Real**

Por defecto, los tests se ejecutan con el navegador visible. Para verlos en acción:

```bash
# El navegador se abre automáticamente (headless está desactivado)
pytest test_home_ticketazo.py -v -s
```

Para ejecutar sin ventana (headless):
- Edita `test_home_ticketazo.py` y descomenta: `chrome_options.add_argument('--headless')`

## 🚀 Comparación Rápida

| Opción | Visualización | Facilidad | Mejor Para |
|--------|---------------|-----------|------------|
| **Playwright UI Mode** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | Desarrollo y debugging |
| **Allure** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | Reportes profesionales |
| **pytest-html** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Reportes rápidos |
| **Screenshots** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Verificación manual |
| **Navegador Visible** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | Ver ejecución en vivo |

## 📝 Ejemplos de Uso

### Ejemplo 1: Playwright UI Mode (Más Visual)

```bash
# Instalar Playwright
pip install playwright pytest-playwright
playwright install chromium

# Ejecutar en modo UI
playwright ui
```

Esto abre una interfaz visual donde puedes:
- Ver los tests ejecutándose paso a paso
- Hacer time travel entre pasos
- Ver screenshots de cada acción
- Inspeccionar elementos
- Ver el timeline completo

### Ejemplo 2: Allure (Reportes Profesionales)

```bash
# Ejecutar tests
pytest --alluredir=allure-results

# Ver reporte
allure serve allure-results
```

El reporte incluye:
- Dashboard con estadísticas
- Timeline de ejecución
- Screenshots automáticos
- Gráficos de tendencias
- Historial de ejecuciones

### Ejemplo 3: pytest-html (Rápido y Simple)

```bash
pytest --html=report.html --self-contained-html
```

Abre `report.html` para ver:
- Lista de tests ejecutados
- Resultados (pass/fail)
- Tiempo de ejecución
- Errores si los hay

## 🎯 Recomendación

**Para desarrollo y debugging:** Usa **Playwright UI Mode** - Es la opción más visual e interactiva.

**Para reportes profesionales:** Usa **Allure** - Genera reportes detallados para compartir con el equipo.

**Para reportes rápidos:** Usa **pytest-html** - Simple y efectivo.

## 📸 Screenshots Automáticos

Los tests ya están configurados para tomar screenshots automáticamente. Puedes encontrarlos en:
```
screenshots/
├── 01_pagina_inicial_20241111_150630.png
├── 02_pagina_cargada_20241111_150631.png
├── 03_verificacion_exitosa_20241111_150632.png
└── final_20241111_150633.png
```

## 🔧 Configuración Avanzada

### Agregar Screenshots a Allure

```python
import allure

def test_example(driver):
    driver.get("https://example.com")
    
    # Screenshot se agrega automáticamente a Allure
    allure.attach(
        driver.get_screenshot_as_png(),
        name="screenshot",
        attachment_type=allure.attachment_type.PNG
    )
```

### Video Recording con Playwright

```python
# En conftest.py
@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context(record_video_dir="videos/")
    page = context.new_page()
    yield page
    context.close()
```

## 📚 Recursos

- [Playwright Python UI Mode](https://playwright.dev/python/docs/ui-mode)
- [Allure Framework](https://docs.qameta.io/allure/)
- [pytest-html](https://pytest-html.readthedocs.io/)


