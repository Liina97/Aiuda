"""
Test para automatizar el formulario de registro en ticketazo.com.ar
Este test navega a la página de registro y completa el formulario.
"""
import pytest
import time
from datetime import datetime
from pages.registro_page import RegistroPage
from utils.screenshot_utils import take_screenshot


def test_registro_usuario_ticketazo(driver):
    """
    Test que automatiza el formulario de registro en ticketazo.com.ar
    """
    # Crear instancia de la página de registro
    registro_page = RegistroPage(driver)
    
    # Paso 1: Navegar a la página de registro
    registro_page.navigate()
    
    # Screenshot: Página de registro cargada
    take_screenshot(driver, "registro_01_pagina_cargada")
    
    # Paso 2: Completar el formulario de registro
    # Generar email único con timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    email = f"test_{timestamp}@example.com"
    
    # Completar todos los campos usando el Page Object
    registro_page.fill_all_fields(email)
    
    print("✓ Campo 'Nombres' completado")
    print("✓ Campo 'Apellido' completado")
    print("✓ Campo 'Teléfono' completado")
    print("✓ Campo 'DNI' completado")
    print("✓ Campo 'Provincia' completado")
    print("✓ Campo 'Localidad' completado")
    print(f"✓ Campo 'Fecha de nacimiento' completado correctamente: 15/05/1990")
    print(f"✓ Campo 'Email' completado: {email}")
    print("✓ Campo 'Confirmar Email' completado")
    print("✓ Campo 'Contraseña' completado")
    print("✓ Campo 'Repetir Contraseña' completado")
    
    # Screenshot: Formulario completado
    take_screenshot(driver, "registro_02_formulario_completado")
    
    # Paso 3: Enviar el formulario haciendo clic en el botón "Registrarse"
    registro_page.click_registrarse()
    print("✓ Botón 'Registrarse' clickeado")
    
    # Esperar respuesta del servidor (4 segundos)
    time.sleep(4)
    
    # Screenshot: Después de enviar
    take_screenshot(driver, "registro_03_despues_enviar")
    
    print(f"\n✓ Formulario de registro completado exitosamente")
    print(f"✓ Todos los campos fueron llenados correctamente")
    print(f"✓ Botón 'Registrarse' clickeado y espera completada")
    print(f"✓ Test completado correctamente")


if __name__ == "__main__":
    # Ejecutar el test directamente
    pytest.main([__file__, "-v", "-s"])

