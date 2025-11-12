#!/bin/bash
# Script para ejecutar tests con diferentes opciones visuales
# En Windows, usa Git Bash o PowerShell

echo "🎨 Opciones de Reportes Visuales para Tests"
echo "============================================"
echo ""
echo "1. Selenium con Screenshots Automáticos"
echo "2. Selenium con Reporte HTML (pytest-html)"
echo "3. Selenium con Allure (Reporte Profesional)"
echo "4. Playwright con UI Mode (Más Visual)"
echo "5. Ejecutar todos los tests"
echo ""
read -p "Selecciona una opción (1-5): " opcion

case $opcion in
    1)
        echo "📸 Ejecutando tests con screenshots automáticos..."
        pytest test_home_ticketazo.py -v -s
        echo "✅ Screenshots guardados en: screenshots/"
        ;;
    2)
        echo "📊 Generando reporte HTML..."
        pytest test_home_ticketazo.py --html=report.html --self-contained-html -v
        echo "✅ Reporte generado: report.html"
        echo "🌐 Abre report.html en tu navegador"
        ;;
    3)
        echo "⭐ Generando reporte Allure..."
        pytest test_home_ticketazo.py --alluredir=allure-results -v
        echo "✅ Datos de Allure generados"
        echo "📊 Para ver el reporte, ejecuta: allure serve allure-results"
        ;;
    4)
        echo "🎭 Ejecutando Playwright UI Mode..."
        echo "⚠️  Asegúrate de tener Playwright instalado:"
        echo "   pip install playwright pytest-playwright"
        echo "   playwright install chromium"
        echo ""
        echo "🚀 Iniciando Playwright UI..."
        playwright ui
        ;;
    5)
        echo "🚀 Ejecutando todos los tests..."
        pytest -v -s
        ;;
    *)
        echo "❌ Opción inválida"
        ;;
esac


