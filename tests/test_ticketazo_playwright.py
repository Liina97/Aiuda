"""
Test con Playwright - Alternativa visual similar a Cypress/Playwright UI Mode
Playwright tiene un modo UI interactivo que permite ver los tests en tiempo real.

INSTALACIÓN:
    pip install playwright pytest-playwright
    playwright install chromium

PARA USAR EL MODO UI VISUAL (Más similar a Cypress):
    playwright ui

O ejecutar este test normalmente:
    pytest tests/test_ticketazo_playwright.py -v -s

NOTA: Si no tienes pytest-playwright instalado, este test usará el fixture
personalizado de conftest.py. Para mejor integración, instala pytest-playwright.
"""
import pytest
import os
from playwright.sync_api import Page, expect, sync_playwright
from config.settings import SCREENSHOTS_DIR

# Crear directorio para screenshots si no existe
SCREENSHOTS_DIR.mkdir(exist_ok=True)


@pytest.fixture(scope="function")
def page():
    """
    Fixture que crea una nueva página en el navegador.
    Playwright maneja automáticamente el navegador.
    """
    # Intentar usar pytest-playwright si está disponible
    try:
        from pytest_playwright.pytest_playwright import page as playwright_page
        yield playwright_page
        return
    except ImportError:
        pass
    
    # Fallback: usar Playwright directamente
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)  # headless=False para ver el navegador
    context = browser.new_context()
    page = context.new_page()
    
    yield page
    
    context.close()
    browser.close()
    playwright.stop()


def test_visit_ticketazo_home_playwright(page: Page):
    """
    Test que visita ticketazo.com.ar usando Playwright.
    Playwright tiene mejor soporte visual y modo UI interactivo.
    
    Para ver este test en modo UI visual:
        playwright ui
    """
    # Navegar a la página
    page.goto("https://ticketazo.com.ar", wait_until="networkidle")
    
    # Playwright automáticamente espera a que la página cargue
    # Verificar el título (con timeout implícito)
    expect(page).to_have_title(containing="Ticketazo", ignore_case=True, timeout=10000)
    
    # Verificar que la URL es correcta
    expect(page).to_have_url("https://ticketazo.com.ar/", timeout=10000)
    
    # Verificar que hay contenido en la página
    body = page.locator("body")
    expect(body).to_be_visible(timeout=10000)
    
    # Tomar screenshot (Playwright lo hace automáticamente en modo UI)
    screenshot_path = SCREENSHOTS_DIR / "playwright_ticketazo.png"
    page.screenshot(path=str(screenshot_path), full_page=True)
    
    print(f"✓ Página visitada exitosamente: {page.url}")
    print(f"✓ Título de la página: {page.title()}")
    print(f"✓ Screenshot guardado: {screenshot_path}")
    print(f"✓ Test completado correctamente con Playwright")


