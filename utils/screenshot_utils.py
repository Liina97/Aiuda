"""
Utilidades para capturas de pantalla
"""
import os
from datetime import datetime
from pathlib import Path
from config.settings import SCREENSHOTS_DIR


def take_screenshot(driver, name, subdirectory=None):
    """
    Toma una captura de pantalla y la guarda en el directorio de screenshots.
    
    Args:
        driver: Instancia del WebDriver
        name: Nombre del screenshot (sin extensión)
        subdirectory: Subdirectorio opcional dentro de screenshots
    
    Returns:
        str: Ruta completa del screenshot guardado
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{name}_{timestamp}.png"
    
    if subdirectory:
        screenshot_dir = SCREENSHOTS_DIR / subdirectory
        screenshot_dir.mkdir(exist_ok=True)
        screenshot_path = screenshot_dir / filename
    else:
        screenshot_path = SCREENSHOTS_DIR / filename
    
    driver.save_screenshot(str(screenshot_path))
    print(f"📸 Screenshot guardado: {screenshot_path}")
    
    return str(screenshot_path)


def take_screenshot_on_failure(driver, test_name):
    """
    Toma un screenshot cuando un test falla.
    
    Args:
        driver: Instancia del WebDriver
        test_name: Nombre del test que falló
    
    Returns:
        str: Ruta completa del screenshot guardado
    """
    return take_screenshot(driver, f"FAILED_{test_name}", subdirectory="failures")


