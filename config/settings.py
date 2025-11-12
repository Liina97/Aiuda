"""
Configuraciones centralizadas del proyecto de automatización
"""
import os
from pathlib import Path

# Directorio raíz del proyecto
BASE_DIR = Path(__file__).parent.parent

# URLs
BASE_URL = "https://ticketazo.com.ar"
HOME_URL = f"{BASE_URL}"
REGISTRO_URL = f"{BASE_URL}/auth/registerUser"
REGISTRO_CLIENTE_URL = f"{BASE_URL}/auth/registerClient"
LOGIN_URL = f"{BASE_URL}/auth/login"
NUEVO_EVENTO_URL = f"{BASE_URL}/newEvent"

# Timeouts
DEFAULT_TIMEOUT = 15
LONG_TIMEOUT = 20
SHORT_TIMEOUT = 5

# Directorios
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"

# Crear directorios si no existen
SCREENSHOTS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Configuración del navegador
HEADLESS = False  # Cambiar a True para ejecutar sin ventana
BROWSER = "chrome"  # chrome, firefox, edge

# Configuración de Chrome
CHROME_OPTIONS = [
    '--no-sandbox',
    '--disable-dev-shm-usage',
    '--disable-blink-features=AutomationControlled',
]

# Datos de prueba
TEST_DATA = {
    "nombres": "Juan",
    "apellido": "Pérez",
    "telefono": "3511234567",
    "dni": "12345678",
    "provincia": "Córdoba",
    "localidad": "Córdoba",
    "fecha_nacimiento": {
        "dia": "15",
        "mes": "05",
        "año": "1990"
    },
    "password": "Test123456!",
}

# Datos de prueba para registro de cliente
TEST_DATA_CLIENTE = {
    "razon_social": "Empresa Test S.A.",
    "cuit": "20123456789",
    "provincia": "Córdoba",
    "localidad": "Córdoba",
    "direccion": "Av. Colón 1234",
    "telefono": "3511234567",
    "password": "Test123456!",
    "tiene_establecimiento": False,  # Switch "Cuento con establecimiento propio"
}

# Credenciales de login
LOGIN_CREDENTIALS = {
    "email": "demo@local.com",
    "password": "Panifa41",
}

# Datos de prueba para nuevo evento
TEST_DATA_EVENTO = {
    "titulo": "Concierto de Prueba",
    "fecha": {
        "dia": "25",
        "mes": "12",
        "año": "2025"
    },
    "edad": "ATP",
    "genero": "Recital",
    "horario": {
        "hora": "20",
        "minuto": "00"
    },
    "duracion": {
        "hora": "2",
        "minuto": "30"
    },
    "lugar_evento": "Teatro Demo",
    "sala": "Sala 1",
    "info": "Este es un evento de prueba creado mediante automatización.",
    # Datos para la segunda página (entradas)
    "activar_preventa": True,
    "nombre_entrada": "General",
    "capacidad": "100",
    "precio_entrada": "5000",
    "precio_preventa": "4000",
    "cantidad_preventa": "50",
    "fecha_preventa_inicio": {
        "dia": "01",
        "mes": "12",
        "año": "2025"
    },
    "fecha_preventa_fin": {
        "dia": "15",
        "mes": "12",
        "año": "2025"
    },
    "sector": "Con Butacas",  # "Con Butacas" o "Sin Butacas"
}

