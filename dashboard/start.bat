@echo off
echo ============================================================
echo   Dashboard de Vendas Globais
echo   Iniciando servidor com setup automatico...
echo ============================================================
echo.

REM Verifica se Python esta instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] Python nao encontrado!
    echo Por favor, instale o Python 3.8+ e adicione ao PATH.
    echo.
    pause
    exit /b 1
)

echo [INFO] Instalando/atualizando dependencias...
pip install -r requirements.txt --quiet

echo.
echo ============================================================
echo   Iniciando servidor Flask...
echo   O setup do banco sera executado automaticamente!
echo ============================================================
echo.

REM Inicia o servidor
python server.py

REM Se o servidor parar, mantem a janela aberta
pause
