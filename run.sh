#!/bin/bash

echo "🚀 Iniciando prueba automatizada con Selenium..."
source ./venv/bin/activate
pip install -r requirements.txt > /dev/null 2>&1

python3 selenium_dev.py

echo "✅ Finalizado. Revisa el resultado en la consola."