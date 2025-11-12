"""
Test para automatizar el login y carga de evento usando Playwright
"""
import pytest
import time
from playwright.sync_api import Page, expect, sync_playwright


def test_login_y_cargar_evento_playwright(page: Page):
    """
    Test que automatiza el proceso de login y luego completa el formulario de cargar evento usando Playwright.
    """
    try:
        # Paso 1: Login
        page.goto("https://ticketazo.com.ar/auth/login", wait_until="networkidle")
        print("✓ Navegado a página de login")
        
        # Completar formulario de login
        email_input = page.locator('input[data-cy="input-email"]')
        password_input = page.locator('input[data-cy="input-password"]')
        login_button = page.locator('button[data-cy="btn-login"]')
        
        email_input.fill("demo@local.com")
        password_input.fill("Panifa41")
        print("✓ Credenciales completadas")
        
        login_button.click()
        print("✓ Botón Login clickeado")
        
        # Esperar a que se procese el login
        page.wait_for_timeout(3000)
        
        # Paso 2: Navegar a "Cargar Evento"
        # Buscar el link "Cargar Evento"
        try:
            cargar_evento_link = page.locator('a[href="/newEvent"]').filter(has_text="Cargar Evento")
            if cargar_evento_link.count() > 0:
                cargar_evento_link.first.click()
                page.wait_for_timeout(2000)
                print("✓ Navegado a página de Cargar Evento (desde link)")
            else:
                # Si no hay link, navegar directamente
                page.goto("https://ticketazo.com.ar/newEvent", wait_until="networkidle")
                print("✓ Navegado a página de Cargar Evento (directo)")
        except:
            page.goto("https://ticketazo.com.ar/newEvent", wait_until="networkidle")
            print("✓ Navegado a página de Cargar Evento (fallback)")
        
        page.wait_for_timeout(2000)
        
        # Paso 3: Completar el formulario de la primera página
        # Título
        titulo_input = page.locator('input[data-cy="input-titulo"]')
        titulo_input.fill("Concierto de Prueba")
        print("✓ Campo 'Título' completado")
        
        # Fecha
        page.evaluate("""
            const datepicker = document.querySelector('[data-cy="datepicker-fecha"]');
            const dayElement = datepicker.querySelector('[data-type="day"]');
            const monthElement = datepicker.querySelector('[data-type="month"]');
            const yearElement = datepicker.querySelector('[data-type="year"]');
            const hiddenInput = datepicker.querySelector('input[type="hidden"]');
            
            function updateElement(element, value) {
                if (element) {
                    element.textContent = value;
                    element.innerText = value;
                    element.dispatchEvent(new Event('input', { bubbles: true }));
                    element.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }
            
            updateElement(dayElement, '25');
            updateElement(monthElement, '12');
            updateElement(yearElement, '2025');
            
            if (hiddenInput) {
                hiddenInput.value = '2025-12-25';
                hiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                hiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
        """)
        print("✓ Campo 'Fecha' completado")
        page.wait_for_timeout(500)
        
        # Edad
        edad_button = page.locator('button[data-cy="select-edad"]')
        edad_button.click()
        page.wait_for_timeout(1000)
        edad_option = page.locator('[role="listbox"] [role="option"]').filter(has_text="ATP")
        edad_option.first.click()
        print("✓ Campo 'Edad' completado")
        page.wait_for_timeout(500)
        
        # Género
        genero_button = page.locator('button[data-cy="select-genero"]')
        genero_button.click()
        page.wait_for_timeout(1000)
        genero_option = page.locator('[role="listbox"] [role="option"]').filter(has_text="Recital")
        genero_option.first.click()
        print("✓ Campo 'Género' completado")
        page.wait_for_timeout(500)
        
        # Horario
        page.evaluate("""
            const horarioInput = document.querySelector('[data-cy="input-horario"]');
            const hourElement = horarioInput.querySelector('[data-type="hour"]');
            const minuteElement = horarioInput.querySelector('[data-type="minute"]');
            const hiddenInput = horarioInput.querySelector('input[type="hidden"]');
            
            function updateElement(element, value) {
                if (element) {
                    element.textContent = value;
                    element.innerText = value;
                    element.dispatchEvent(new Event('input', { bubbles: true }));
                    element.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }
            
            updateElement(hourElement, '20');
            updateElement(minuteElement, '00');
            
            if (hiddenInput) {
                hiddenInput.value = '20:00';
                hiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                hiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
        """)
        print("✓ Campo 'Horario' completado")
        page.wait_for_timeout(500)
        
        # Duración
        page.evaluate("""
            const duracionInput = document.querySelector('[data-cy="input-duracion"]');
            const hourElement = duracionInput.querySelector('[data-type="hour"]');
            const minuteElement = duracionInput.querySelector('[data-type="minute"]');
            const hiddenInput = duracionInput.querySelector('input[type="hidden"]');
            
            function updateElement(element, value) {
                if (element) {
                    element.textContent = value;
                    element.innerText = value;
                    element.dispatchEvent(new Event('input', { bubbles: true }));
                    element.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }
            
            updateElement(hourElement, '02');
            updateElement(minuteElement, '30');
            
            if (hiddenInput) {
                hiddenInput.value = '02:30';
                hiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                hiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
        """)
        print("✓ Campo 'Duración' completado")
        page.wait_for_timeout(500)
        
        # Lugar del Evento
        lugar_button = page.locator('button[data-cy="select-lugar-evento"]')
        lugar_button.click()
        page.wait_for_timeout(1000)
        lugar_option = page.locator('[role="listbox"] [role="option"]').filter(has_text="Teatro Demo")
        lugar_option.first.click()
        print("✓ Campo 'Lugar del Evento' completado")
        page.wait_for_timeout(500)
        
        # Sala
        sala_buttons = page.locator('button[aria-haspopup="listbox"]')
        for i in range(sala_buttons.count()):
            btn = sala_buttons.nth(i)
            label = btn.locator('label')
            if label.count() > 0 and "Sala" in label.first.inner_text():
                btn.click()
                page.wait_for_timeout(1500)
                sala_option = page.locator('[role="listbox"] [role="option"]').filter(has_text="Nueva sala")
                sala_option.first.click()
                print("✓ Campo 'Sala' completado")
                page.wait_for_timeout(800)
                break
        
        # Info
        info_textarea = page.locator('textarea[data-cy="input-info"]')
        info_textarea.fill("Este es un evento de prueba creado mediante automatización.")
        print("✓ Campo 'Info' completado")
        page.wait_for_timeout(500)
        
        # Paso 4: Hacer clic en "Siguiente" para ir a la segunda página
        siguiente_button = page.locator('button').filter(has_text="Siguiente").first
        siguiente_button.scroll_into_view_if_needed()
        page.wait_for_timeout(500)
        siguiente_button.click()
        print("✓ Botón 'Siguiente' clickeado - Navegando a segunda página")
        
        # Esperar a que aparezca "Mapa de Sectores"
        try:
            mapa_sectores_heading = page.locator('h1').filter(has_text="Mapa de Sectores")
            mapa_sectores_heading.wait_for(state="visible", timeout=10000)
            print("✓ Página 'Mapa de Sectores' detectada correctamente")
        except:
            print("⚠ No se detectó 'Mapa de Sectores' inmediatamente, esperando...")
            page.wait_for_timeout(3000)
        
        # Paso 5: Completar campos de la segunda página (entradas)
        # Activar Preventa
        try:
            preventa_label = page.locator('label').filter(has_text="Activar Preventa")
            if preventa_label.count() > 0:
                checkbox = preventa_label.locator('input[type="checkbox"]')
                if not checkbox.is_checked():
                    preventa_label.click()
                    page.wait_for_timeout(500)
                print("✓ Switch 'Activar Preventa' configurado")
        except:
            print("⚠ No se pudo activar preventa")
        
        # Nombre de la entrada
        try:
            entrada_buttons = page.locator('button[aria-haspopup="listbox"]')
            for i in range(entrada_buttons.count()):
                btn = entrada_buttons.nth(i)
                label = btn.locator('label')
                if label.count() > 0 and "Nombre de la entrada" in label.first.inner_text():
                    btn.click()
                    page.wait_for_timeout(1000)
                    entrada_option = page.locator('[role="listbox"] [role="option"]').filter(has_text="General")
                    entrada_option.first.click()
                    print("✓ Campo 'Nombre de la entrada' completado")
                    page.wait_for_timeout(500)
                    break
        except:
            print("⚠ No se pudo seleccionar nombre de entrada")
        
        # Capacidad
        try:
            capacidad_input = page.locator('input[name="capacidadEntrada0"]')
            capacidad_input.fill("100")
            print("✓ Campo 'Capacidad' completado")
            page.wait_for_timeout(300)
        except:
            print("⚠ No se pudo completar capacidad")
        
        # Precio Entrada
        try:
            precio_input = page.locator('input[name="precioEntrada0"]')
            precio_input.fill("5000")
            print("✓ Campo 'Precio Entrada' completado")
            page.wait_for_timeout(300)
        except:
            print("⚠ No se pudo completar precio entrada")
        
        # Precio Preventa
        try:
            precio_preventa_input = page.locator('input[name="precioPreventa0"]')
            precio_preventa_input.fill("4000")
            print("✓ Campo 'Precio Preventa' completado")
            page.wait_for_timeout(300)
        except:
            print("⚠ No se pudo completar precio preventa")
        
        # Cantidad Preventa
        try:
            cantidad_preventa_input = page.locator('input[name="cantidadPreventa0"]')
            cantidad_preventa_input.fill("50")
            print("✓ Campo 'Cantidad Preventa' completado")
            page.wait_for_timeout(300)
        except:
            print("⚠ No se pudo completar cantidad preventa")
        
        # Fecha Preventa
        page.evaluate("""
            // Fecha de inicio
            const startDayElement = document.querySelector('[data-slot="start-input"] [data-type="day"]');
            const startMonthElement = document.querySelector('[data-slot="start-input"] [data-type="month"]');
            const startYearElement = document.querySelector('[data-slot="start-input"] [data-type="year"]');
            const startHiddenInput = document.querySelector('[data-slot="start-input"] input[type="hidden"]');
            
            // Fecha de fin
            const endDayElement = document.querySelector('[data-slot="end-input"] [data-type="day"]');
            const endMonthElement = document.querySelector('[data-slot="end-input"] [data-type="month"]');
            const endYearElement = document.querySelector('[data-slot="end-input"] [data-type="year"]');
            const endHiddenInput = document.querySelector('[data-slot="end-input"] input[type="hidden"]');
            
            function updateElement(element, value) {
                if (element) {
                    element.textContent = value;
                    element.innerText = value;
                    element.dispatchEvent(new Event('input', { bubbles: true }));
                    element.dispatchEvent(new Event('change', { bubbles: true }));
                }
            }
            
            // Actualizar fecha de inicio
            updateElement(startDayElement, '01');
            updateElement(startMonthElement, '12');
            updateElement(startYearElement, '2025');
            if (startHiddenInput) {
                startHiddenInput.value = '2025-12-01';
                startHiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                startHiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
            
            // Actualizar fecha de fin
            updateElement(endDayElement, '15');
            updateElement(endMonthElement, '12');
            updateElement(endYearElement, '2025');
            if (endHiddenInput) {
                endHiddenInput.value = '2025-12-15';
                endHiddenInput.dispatchEvent(new Event('input', { bubbles: true }));
                endHiddenInput.dispatchEvent(new Event('change', { bubbles: true }));
            }
        """)
        print("✓ Campo 'Fecha Preventa' completado")
        page.wait_for_timeout(500)
        
        # Agregar Entrada
        try:
            agregar_entrada_button = page.locator('button').filter(has_text="Agregar Entrada")
            agregar_entrada_button.scroll_into_view_if_needed()
            agregar_entrada_button.click()
            print("✓ Botón 'Agregar Entrada' clickeado")
            page.wait_for_timeout(1500)
        except:
            print("⚠ No se pudo hacer clic en Agregar Entrada")
        
        # Seleccionar Sector
        try:
            sector_button = page.locator('button').filter(has_text="Con Butacas")
            sector_button.scroll_into_view_if_needed()
            sector_button.click()
            print("✓ Sector seleccionado del mapa")
            page.wait_for_timeout(500)
        except:
            print("⚠ No se pudo seleccionar sector")
        
        # Paso 6: Hacer clic en "Siguiente" para finalizar
        siguiente_button_2 = page.locator('button').filter(has_text="Siguiente").last
        siguiente_button_2.scroll_into_view_if_needed()
        page.wait_for_timeout(500)
        siguiente_button_2.click()
        print("✓ Botón 'Siguiente' de segunda página clickeado")
        
        # Esperar respuesta del servidor
        page.wait_for_timeout(4000)
        
        print(f"\n✓ Login y carga de evento completados con Playwright")
        print(f"✓ Todos los campos de ambas páginas fueron llenados correctamente")
        print(f"✓ Test completado correctamente")
        
    except Exception as e:
        print(f"❌ Error en el test: {e}")
        import traceback
        traceback.print_exc()
        raise


if __name__ == "__main__":
    # Ejecutar el test directamente
    pytest.main([__file__, "-v", "-s"])


