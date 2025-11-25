# 🚀 Como Dar Start no Projeto

## Método 1: Script Automático (Mais Fácil) ⚡

### Windows
```bash
# Duplo clique no arquivo ou execute no terminal:
start-all.bat
```

### Linux/Mac
```bash
chmod +x start-all.sh
./start-all.sh
```

O script vai:
1. ✅ Criar ambiente virtual (se não existir)
2. ✅ Instalar dependências (se necessário)
3. ✅ Criar dataset (se não existir)
4. ✅ Iniciar backend na porta 8000
5. ✅ Iniciar frontend na porta 3000

---

## Método 2: Manual (Passo a Passo) 📋

### 1️⃣ Backend

Abra um terminal:

```bash
# Entrar na pasta
cd Back-end

# Criar ambiente virtual (primeira vez)
python -m venv venv

# Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Instalar dependências (primeira vez)
pip install -r requirements.txt

# Criar dados (primeira vez)
python create_dataset.py

# Iniciar servidor
uvicorn app.main:app --reload
```

✅ Backend rodando em: **http://localhost:8000**  
📚 Documentação: **http://localhost:8000/docs**

---

### 2️⃣ Frontend

Abra **OUTRO terminal** (deixe o backend rodando):

```bash
# Entrar na pasta
cd hotel-finder-front

# Instalar dependências (primeira vez)
npm install
# ou
pnpm install

# Iniciar servidor
npm run dev
# ou
pnpm dev
```

✅ Frontend rodando em: **http://localhost:3000**

---

## Método 3: Quick Start (Usando pnpm) 🏃

Se você tem pnpm instalado:

### Terminal 1 - Backend:
```bash
cd Back-end
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
python create_dataset.py
uvicorn app.main:app --reload
```

### Terminal 2 - Frontend:
```bash
cd hotel-finder-front
pnpm install
pnpm dev
```

---

## 🎯 Verificar se Está Funcionando

### Backend:
```bash
# Testar health check
curl http://localhost:8000/health

# Ou abra no navegador:
http://localhost:8000/docs
```

### Frontend:
```bash
# Abra no navegador:
http://localhost:3000
```

Se ambos abrirem, está tudo funcionando! 🎉

---

## 📊 O Que Você Verá

### Backend (http://localhost:8000/docs)
- Interface Swagger com todos os endpoints
- Documentação interativa da API
- Possibilidade de testar as requisições

### Frontend (http://localhost:3000)
- Página inicial com busca de hotéis
- Lista de hotéis carregada da API
- Formulário de busca funcional
- Filtros por cidade e preço

---

## 🔧 Comandos Úteis

### Parar os servidores:
- Pressione `Ctrl + C` em cada terminal

### Reinstalar dependências:

Backend:
```bash
cd Back-end
pip install -r requirements.txt --force-reinstall
```

Frontend:
```bash
cd hotel-finder-front
rm -rf node_modules
npm install
```

### Recriar dataset:
```bash
cd Back-end
python create_dataset.py
```

---

## ❗ Troubleshooting

### "Port already in use"
```bash
# Windows - Matar processo na porta 8000
netstat -ano | findstr :8000
taskkill /PID [número_do_pid] /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### "Module not found"
```bash
# Backend
cd Back-end
pip install -r requirements.txt

# Frontend
cd hotel-finder-front
npm install
```

### "Python not found"
- Instale Python 3.10+ de python.org
- Adicione ao PATH durante instalação

### "Node not found"
- Instale Node.js 18+ de nodejs.org

---

## 🎊 Resumo Rápido

**Windows:**
```bash
start-all.bat
```

**Manual (2 terminais):**

Terminal 1:
```bash
cd Back-end
venv\Scripts\activate
uvicorn app.main:app --reload
```

Terminal 2:
```bash
cd hotel-finder-front
npm run dev
```

**Pronto!** 🚀
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- Docs: http://localhost:8000/docs
