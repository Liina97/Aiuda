# 🚀 Guía para Ejecutar Tests Manualmente

Esta guía explica todas las formas de ejecutar los tests de automatización manualmente.

## 📋 Opciones de Ejecución

### 1. **Ejecutar un Test Específico**

```bash
# Test de la página principal
pytest tests/test_home_ticketazo.py -v -s

# Test del formulario de registro
pytest tests/test_registro_ticketazo.py -v -s

# Test con Playwright
pytest tests/test_ticketazo_playwright.py -v -s
```

### 2. **Ejecutar Todos los Tests**

```bash
# Ejecutar todos los tests
pytest -v -s

# Ejecutar todos los tests con más información
pytest -v -s --tb=short
```

### 3. **Ejecutar desde el Código Python**

Puedes ejecutar los tests directamente desde el código:

```python
# Al final de cada archivo de test hay:
if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
```

Entonces puedes ejecutar:
```bash
python test_home_ticketazo.py
python test_registro_ticketazo.py
```

### 4. **Opciones Útiles de Pytest**

```bash
# Ver salida detallada (print statements)
pytest -v -s

# Ver solo los nombres de los tests
pytest --collect-only

# Ejecutar y detenerse en el primer fallo
pytest -x

# Ejecutar tests que contengan una palabra clave
pytest -k "registro" -v

# Ejecutar con más información de errores
pytest --tb=long

# Ejecutar con menos información de errores
pytest --tb=short

# Ejecutar tests en paralelo (más rápido)
pytest -n auto
```

### 5. **Ejecutar con Reportes Visuales**

```bash
# Reporte HTML simple
pytest test_home_ticketazo.py --html=report.html --self-contained-html

# Reporte Allure (requiere instalación)
pytest --alluredir=allure-results
allure serve allure-results

# Ver el reporte HTML generado
# Abre report.html en tu navegador
```

### 6. **Ejecutar Tests Específicos por Nombre**

```bash
# Ejecutar un test específico por nombre
pytest test_home_ticketazo.py::test_visit_ticketazo_home -v -s

pytest test_registro_ticketazo.py::test_registro_usuario_ticketazo -v -s
```

### 7. **Usar los Scripts de Ejecución**

```bash
# En Windows (PowerShell)
.\run_tests_visual.ps1

# En Linux/Mac (Bash)
bash run_tests_visual.sh
```

## 🖥️ Ejecutar desde Diferentes Entornos

### **Desde la Terminal/CMD (Windows)**

```cmd
# Navegar al directorio del proyecto
cd C:\Users\Facundo Pasqua\Desktop\Paulona

# Activar entorno virtual (si lo tienes)
venv\Scripts\activate

# Ejecutar tests
pytest test_home_ticketazo.py -v -s
```

### **Desde PowerShell (Windows)**

```powershell
# Navegar al directorio
cd "C:\Users\Facundo Pasqua\Desktop\Paulona"

# Activar entorno virtual
.\venv\Scripts\Activate.ps1

# Ejecutar tests
pytest test_home_ticketazo.py -v -s
```

### **Desde Git Bash (Windows)**

```bash
cd "/c/Users/Facundo Pasqua/Desktop/Paulona"
source venv/Scripts/activate
pytest test_home_ticketazo.py -v -s
```

### **Desde VS Code / Cursor**

1. Abre la terminal integrada (Ctrl + `)
2. Navega al directorio del proyecto
3. Ejecuta los comandos de pytest

O usa el panel de Testing de VS Code:
- Abre el panel de Testing (icono de probeta)
- Verás todos los tests disponibles
- Haz clic en el icono de "play" junto a cada test

### **Desde PyCharm**

1. Click derecho en el archivo de test
2. Selecciona "Run 'pytest in test_...'"
3. O usa el botón de "Run" junto a cada función de test

## 📝 Ejemplos Prácticos

### Ejemplo 1: Ejecutar solo el test de registro

```bash
pytest tests/test_registro_ticketazo.py -v -s
```

### Ejemplo 2: Ejecutar todos los tests y generar reporte HTML

```bash
pytest -v --html=report.html --self-contained-html
```

### Ejemplo 3: Ejecutar tests y ver screenshots

```bash
# Los screenshots se guardan automáticamente en screenshots/
pytest test_registro_ticketazo.py -v -s

# Ver los screenshots generados
# Windows:
explorer screenshots

# Linux/Mac:
open screenshots  # o nautilus screenshots
```

### Ejemplo 4: Ejecutar con modo headless (sin ventana)

Edita el archivo de test y descomenta:
```python
chrome_options.add_argument('--headless')
```

Luego ejecuta normalmente:
```bash
pytest test_home_ticketazo.py -v
```

## 🔧 Solución de Problemas

### Si pytest no se encuentra:

```bash
# Instalar pytest
pip install pytest

# O instalar todas las dependencias
pip install -r requirements.txt
```

### Si ChromeDriver no se encuentra:

No hay problema, `webdriver-manager` lo descarga automáticamente.

### Si los tests fallan:

```bash
# Ver más detalles del error
pytest -v -s --tb=long

# Ver solo el error sin stacktrace completo
pytest -v -s --tb=line
```

## 📊 Comandos Más Usados

```bash
# El más común: ejecutar un test específico con salida detallada
pytest test_registro_ticketazo.py -v -s

# Ejecutar todos los tests
pytest -v -s

# Ejecutar y generar reporte HTML
pytest --html=report.html --self-contained-html -v
```

## 💡 Tips

1. **Usa `-v` (verbose)** para ver qué tests se están ejecutando
2. **Usa `-s`** para ver los `print()` statements en la consola
3. **Usa `-x`** para detener en el primer fallo
4. **Los screenshots** se guardan automáticamente en `screenshots/`
5. **El navegador se abre** por defecto para que veas la ejecución (a menos que uses `--headless`)

