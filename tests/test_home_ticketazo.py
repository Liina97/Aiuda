"""
Test spec para visitar ticketazo.com.ar
Este test verifica que la página principal de Ticketazo carga correctamente.
"""
import pytest
import time
from pages.home_page import HomePage
from utils.screenshot_utils import take_screenshot
from utils.wait_utils import wait_for_page_load


def test_visit_ticketazo_home(driver):
    """
    Test que visita la home de ticketazo.com.ar y verifica elementos básicos.
    """
    # Crear instancia de la página
    home_page = HomePage(driver)
    
    # Navegar a la página
    home_page.navigate()
    
    # Esperar un momento adicional para que los recursos se carguen
    time.sleep(2)
    
    # Captura de pantalla: Página cargada completamente
    take_screenshot(driver, "01_pagina_cargada")
    
    # Verificar que estamos en la página correcta
    assert home_page.is_page_loaded(), \
        f"La página no contiene 'ticketazo' en el título o URL. Título: {home_page.get_title()}, URL: {home_page.get_current_url()}"
    
    # Verificar que la página tiene contenido
    body = home_page.get_body_element()
    assert body is not None, "El body de la página no se encontró"
    
    # Captura de pantalla: Verificación exitosa
    take_screenshot(driver, "02_verificacion_exitosa")
    
    print(f"✓ Página visitada exitosamente: {home_page.get_current_url()}")
    print(f"✓ Título de la página: {home_page.get_title()}")
    print(f"✓ Test completado correctamente")


if __name__ == "__main__":
    # Ejecutar el test directamente
    pytest.main([__file__, "-v", "-s"])


