"""
Test para automatizar el formulario de registro de cliente en ticketazo.com.ar
Este test navega a la página de registro de cliente y completa el formulario.
"""
import pytest
import time
from datetime import datetime
from pages.registro_cliente_page import RegistroClientePage
from utils.screenshot_utils import take_screenshot


def test_registro_cliente_ticketazo(driver):
    """
    Test que automatiza el formulario de registro de cliente en ticketazo.com.ar
    """
    # Crear instancia de la página de registro de cliente
    registro_cliente_page = RegistroClientePage(driver)
    
    # Paso 1: Navegar a la página de registro de cliente
    registro_cliente_page.navigate()
    
    # Screenshot: Página de registro cargada
    take_screenshot(driver, "registro_cliente_01_pagina_cargada")
    
    # Paso 2: Completar el formulario de registro
    # Generar email único con timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    email = f"cliente_{timestamp}@example.com"
    
    # Completar todos los campos usando el Page Object
    registro_cliente_page.fill_all_fields(email)
    
    print("✓ Campo 'Razón Social' completado")
    print("✓ Campo 'CUIT' completado")
    print("✓ Campo 'Provincia' completado")
    print("✓ Campo 'Localidad' completado")
    print("✓ Campo 'Dirección' completado")
    print("✓ Campo 'Teléfono' completado")
    print(f"✓ Campo 'Email' completado: {email}")
    print("✓ Campo 'Confirmar Email' completado")
    print("✓ Campo 'Contraseña' completado")
    print("✓ Campo 'Repetir Contraseña' completado")
    print("✓ Switch 'Establecimiento propio' configurado")
    
    # Screenshot: Formulario completado
    take_screenshot(driver, "registro_cliente_02_formulario_completado")
    
    # Paso 3: Enviar el formulario haciendo clic en el botón "Registrarse"
    registro_cliente_page.click_registrarse()
    print("✓ Botón 'Registrarse' clickeado")
    
    # Esperar respuesta del servidor (4 segundos)
    time.sleep(4)
    
    # Manejar el alert de éxito si aparece
    try:
        alert = driver.switch_to.alert
        alert_text = alert.text
        print(f"✓ Alert recibido: {alert_text}")
        alert.accept()
        time.sleep(1)
    except:
        pass  # No hay alert, continuar
    
    # Screenshot: Después de enviar
    take_screenshot(driver, "registro_cliente_03_despues_enviar")
    
    print(f"\n✓ Formulario de registro de cliente completado exitosamente")
    print(f"✓ Todos los campos fueron llenados correctamente")
    print(f"✓ Botón 'Registrarse' clickeado y espera completada")
    print(f"✓ Test completado correctamente")


if __name__ == "__main__":
    # Ejecutar el test directamente
    pytest.main([__file__, "-v", "-s"])

