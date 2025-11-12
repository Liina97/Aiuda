# Script PowerShell para ejecutar tests con diferentes opciones visuales
# Ejecutar: .\run_tests_visual.ps1

Write-Host "🎨 Opciones de Reportes Visuales para Tests" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Selenium con Screenshots Automáticos"
Write-Host "2. Selenium con Reporte HTML (pytest-html)"
Write-Host "3. Selenium con Allure (Reporte Profesional)"
Write-Host "4. Playwright con UI Mode (Más Visual)"
Write-Host "5. Ejecutar todos los tests"
Write-Host ""
$opcion = Read-Host "Selecciona una opción (1-5)"

switch ($opcion) {
    "1" {
        Write-Host "📸 Ejecutando tests con screenshots automáticos..." -ForegroundColor Yellow
        pytest test_home_ticketazo.py -v -s
        Write-Host "✅ Screenshots guardados en: screenshots/" -ForegroundColor Green
    }
    "2" {
        Write-Host "📊 Generando reporte HTML..." -ForegroundColor Yellow
        pytest test_home_ticketazo.py --html=report.html --self-contained-html -v
        Write-Host "✅ Reporte generado: report.html" -ForegroundColor Green
        Write-Host "🌐 Abre report.html en tu navegador" -ForegroundColor Cyan
    }
    "3" {
        Write-Host "⭐ Generando reporte Allure..." -ForegroundColor Yellow
        pytest test_home_ticketazo.py --alluredir=allure-results -v
        Write-Host "✅ Datos de Allure generados" -ForegroundColor Green
        Write-Host "📊 Para ver el reporte, ejecuta: allure serve allure-results" -ForegroundColor Cyan
    }
    "4" {
        Write-Host "🎭 Ejecutando Playwright UI Mode..." -ForegroundColor Yellow
        Write-Host "⚠️  Asegúrate de tener Playwright instalado:" -ForegroundColor Yellow
        Write-Host "   pip install playwright pytest-playwright" -ForegroundColor White
        Write-Host "   playwright install chromium" -ForegroundColor White
        Write-Host ""
        Write-Host "🚀 Iniciando Playwright UI..." -ForegroundColor Green
        playwright ui
    }
    "5" {
        Write-Host "🚀 Ejecutando todos los tests..." -ForegroundColor Yellow
        pytest -v -s
    }
    default {
        Write-Host "❌ Opción inválida" -ForegroundColor Red
    }
}


