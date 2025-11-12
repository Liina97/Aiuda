"""
Configuración global de pytest para el proyecto.
Este archivo se ejecuta automáticamente antes de los tests.
"""
import pytest
import os
from datetime import datetime
from utils.driver_manager import create_chrome_driver
from utils.screenshot_utils import take_screenshot
from config.settings import SCREENSHOTS_DIR


@pytest.fixture(scope="function")
def driver():
    """
    Fixture que inicializa y cierra el driver de Chrome.
    Usa la gestión centralizada de drivers.
    """
    driver = create_chrome_driver()
    
    yield driver
    
    # Tomar screenshot final antes de cerrar
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_path = os.path.join(SCREENSHOTS_DIR, f"final_{timestamp}.png")
        driver.save_screenshot(screenshot_path)
    except Exception as e:
        print(f"No se pudo tomar screenshot final: {e}")
    
    # Cerrar el navegador después del test
    driver.quit()


# Intentar importar pytest-playwright si está disponible
try:
    from pytest_playwright.pytest_playwright import page as playwright_page_fixture
    HAS_PLAYWRIGHT_PLUGIN = True
except ImportError:
    HAS_PLAYWRIGHT_PLUGIN = False
    # Intentar importar Playwright directamente (solo si está instalado)
    try:
        from playwright.sync_api import sync_playwright
        
        @pytest.fixture(scope="function")
        def page():
            """
            Fixture que crea una nueva página en el navegador usando Playwright.
            Playwright maneja automáticamente el navegador.
            """
            playwright = sync_playwright().start()
            browser = playwright.chromium.launch(headless=False)  # headless=False para ver el navegador
            context = browser.new_context()
            page = context.new_page()
            
            yield page
            
            context.close()
            browser.close()
            playwright.stop()
    except ImportError:
        # Playwright no está instalado, no crear fixtures
        pass

