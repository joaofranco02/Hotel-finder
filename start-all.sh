#!/bin/bash
# Script para iniciar Backend e Frontend simultaneamente

echo "🚀 Iniciando Hotel Finder..."
echo ""

# Função para iniciar o backend
start_backend() {
    echo "📦 Iniciando Backend..."
    cd Back-end
    
    # Verificar se venv existe
    if [ ! -d "venv" ]; then
        echo "⚙️  Criando ambiente virtual..."
        python -m venv venv
    fi
    
    # Ativar venv
    source venv/Scripts/activate 2>/dev/null || source venv/bin/activate
    
    # Instalar dependências se necessário
    if ! pip show fastapi > /dev/null 2>&1; then
        echo "📥 Instalando dependências..."
        pip install -r requirements.txt
    fi
    
    # Criar dataset se não existir
    if [ ! -f "dataset/hoteis.xlsx" ]; then
        echo "📊 Criando dataset..."
        python create_dataset.py
    fi
    
    echo "✅ Backend iniciado em http://localhost:8000"
    uvicorn app.main:app --reload
}

# Função para iniciar o frontend
start_frontend() {
    echo "🎨 Iniciando Frontend..."
    cd hotel-finder-front
    
    # Instalar dependências se necessário
    if [ ! -d "node_modules" ]; then
        echo "📥 Instalando dependências..."
        npm install
    fi
    
    echo "✅ Frontend iniciado em http://localhost:3000"
    npm run dev
}

# Iniciar em paralelo
start_backend &
sleep 3
start_frontend &

wait
