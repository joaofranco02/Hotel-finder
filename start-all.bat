@echo off
REM Script para iniciar Backend e Frontend no Windows

echo.
echo ========================================
echo    🏨 Hotel Finder - Inicializacao
echo ========================================
echo.

REM Verificar se está no diretório correto
if not exist "Back-end" (
    echo ❌ Erro: Execute este script na pasta raiz do projeto
    pause
    exit /b 1
)

echo 📦 Iniciando Backend...
echo.

REM Abrir novo terminal para o Backend
start "Hotel Finder - Backend" cmd /k "cd Back-end && (if not exist venv (echo Criando ambiente virtual... && python -m venv venv)) && venv\Scripts\activate.bat && (pip show fastapi >nul 2>&1 || (echo Instalando dependencias... && pip install -r requirements.txt)) && (if not exist dataset\hoteis.xlsx (echo Criando dataset... && python create_dataset.py)) && echo. && echo ✅ Backend rodando em http://localhost:8000 && echo 📚 Docs: http://localhost:8000/docs && echo. && uvicorn app.main:app --reload"

REM Aguardar 5 segundos
timeout /t 5 /nobreak >nul

echo 🎨 Iniciando Frontend...
echo.

REM Abrir novo terminal para o Frontend
start "Hotel Finder - Frontend" cmd /k "cd hotel-finder-front && (if not exist node_modules (echo Instalando dependencias... && npm install)) && echo. && echo ✅ Frontend rodando em http://localhost:3000 && echo. && npm run dev"

echo.
echo ========================================
echo    ✅ Projeto iniciado com sucesso!
echo ========================================
echo.
echo 🌐 Frontend: http://localhost:3000
echo 🔌 Backend:  http://localhost:8000
echo 📚 API Docs: http://localhost:8000/docs
echo.
echo Pressione Ctrl+C em cada janela para parar os servidores
echo.

pause
