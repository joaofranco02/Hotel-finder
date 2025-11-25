# 🏨 Hotel Finder API

API REST completa construída com **FastAPI** para busca e consulta de hotéis.

## ✨ Características

✅ Busca de hotéis com filtros avançados (nome, cidade, preço, classificação)  
✅ Endpoints RESTful bem documentados  
✅ Documentação interativa (Swagger/ReDoc)  
✅ Sistema de cache para performance  
✅ Validação automática com Pydantic  
✅ CORS configurado para frontend  
✅ Testes automatizados incluídos  

---

## 🚀 Início Rápido

### Método 1: Script Automático (Recomendado)

```bash
# Execute o script de setup automático
python start.py
```

O script irá:
1. ✅ Verificar Python 3.10+
2. ✅ Criar ambiente virtual
3. ✅ Instalar dependências
4. ✅ Criar dataset de exemplo
5. ✅ Iniciar o servidor

### Método 2: Manual

```bash
# 1. Criar ambiente virtual
python -m venv venv

# 2. Ativar ambiente virtual
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Criar dataset
python create_dataset.py

# 5. Iniciar servidor
uvicorn app.main:app --reload
```

### Método 3: Script Bash/Batch

```bash
# Windows
run.bat

# Linux/Mac
chmod +x run.sh
./run.sh
```

---

## 📚 Documentação

Após iniciar o servidor, acesse:

- **🎯 Swagger UI**: http://localhost:8000/docs  
  *Documentação interativa com testes*

- **📖 ReDoc**: http://localhost:8000/redoc  
  *Documentaç  *Verificar status da API*
ão alternativa*

- **❤️ Health Check**: http://localhost:8000/health  

---

## 🔍 Endpoints Disponíveis

### 📋 Listar Hotéis
```http
GET /api/v1/hotels
```

**Query Parameters:**
- `search` - Buscar por nome
- `cidade` - Filtrar por cidade
- `min_price` - Preço mínimo
- `max_price` - Preço máximo
- `min_rating` - Classificação mínima (0-5)
- `limit` - Máximo de resultados (padrão: 50)
- `offset` - Paginação

**Exemplo:**
```bash
curl "http://localhost:8000/api/v1/hotels?cidade=Lisboa&max_price=200"
```

### 🏷️ Buscar Hotel por ID
```http
GET /api/v1/hotels/{id}
```

### 🔎 Busca Rápida
```http
GET /api/v1/hotels/search/query?q={termo}
```

### 🏙️ Listar Cidades
```http
GET /api/v1/hotels/filters/cities
```

### 💰 Faixa de Preços
```http
GET /api/v1/hotels/filters/price-range
```

### 📊 Estatísticas
```http
GET /api/v1/hotels/stats/overview
```

Ver **[API_EXAMPLES.md](API_EXAMPLES.md)** para mais exemplos.

---

## 📦 Estrutura do Projeto

```
Back-end/
├── app/
│   ├── api/v1/endpoints/    # Rotas da API
│   │   ├── hotels.py        # Endpoints de hotéis
│   │   └── health.py        # Health check
│   ├── core/                # Configurações
│   │   └── config.py        # Settings
│   ├── models/              # Schemas Pydantic
│   │   ├── hotel.py         # Modelo Hotel
│   │   └── response.py      # Modelos de resposta
│   ├── services/            # Lógica de negócio
│   │   └── hotels_service.py
│   ├── utils/               # Utilitários
│   │   ├── read_xlsx.py     # Leitor XLSX
│   │   └── formatters.py    # Formatadores
│   ├── tests/               # Testes
│   └── main.py              # Entry point
├── dataset/                 # Dados
│   └── hoteis.xlsx         # Dataset Excel
├── requirements.txt         # Dependências
├── .env                    # Configurações
├── start.py                # Setup automático
└── create_dataset.py       # Criar dados de exemplo
```

---

## 🧪 Testes

```bash
# Executar todos os testes
pytest

# Com cobertura
pytest --cov=app

# Apenas um arquivo
pytest app/tests/test_api/test_hotels.py
```

---

## 🔌 Integração com Frontend

### Exemplo básico:

```typescript
// Buscar hotéis
const response = await fetch('http://localhost:8000/api/v1/hotels');
const data = await response.json();
console.log(data.results);

// Com filtros
const filtered = await fetch(
  'http://localhost:8000/api/v1/hotels?cidade=Lisboa&max_price=200'
);
```

Ver **[INTEGRATION.md](INTEGRATION.md)** para exemplos completos com React/Next.js.

---

## 📖 Documentação Adicional

- **[SETUP.md](SETUP.md)** - Guia detalhado de instalação
- **[INTEGRATION.md](INTEGRATION.md)** - Integração com frontend
- **[API_EXAMPLES.md](API_EXAMPLES.md)** - Exemplos de uso
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Resumo do projeto

---

## 🛠️ Tecnologias

- **[FastAPI](https://fastapi.tiangolo.com)** - Framework web moderno
- **[Pydantic](https://docs.pydantic.dev)** - Validação de dados
- **[Pandas](https://pandas.pydata.org)** - Manipulação de dados
- **[Uvicorn](https://www.uvicorn.org)** - Servidor ASGI
- **[openpyxl](https://openpyxl.readthedocs.io)** - Leitura de Excel

---

## 🔧 Configuração

Edite o arquivo `.env`:

```env
# Porta do servidor
PORT=8000

# URLs permitidas (CORS)
BACKEND_CORS_ORIGINS=["http://localhost:3000"]

# Cache
CACHE_ENABLED=True
CACHE_TTL=3600

# Dataset
DATASET_PATH=./dataset/hoteis.xlsx
```

---

## 💾 Dataset

O dataset de exemplo inclui **15 hotéis** em diversas cidades:
- Lisboa, Porto (Portugal)
- São Paulo, Rio de Janeiro, Salvador, etc. (Brasil)

Para adicionar mais hotéis:
1. Edite `dataset/hoteis.xlsx`
2. Ou execute `python create_dataset.py` para recriar

---

## ❗ Troubleshooting

### Porta já em uso
```bash
uvicorn app.main:app --reload --port 8001
```

### Dataset não encontrado
```bash
python create_dataset.py
```

### Módulo não encontrado
```bash
pip install -r requirements.txt
```

---

## 🚀 Deploy

### Docker (futuro)
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Heroku
```bash
heroku create meu-hotel-finder
git push heroku main
```

---

## 🎯 Próximos Passos

- [ ] Migrar de XLSX para PostgreSQL
- [ ] Adicionar autenticação JWT
- [ ] Implementar cache Redis
- [ ] Adicionar upload de imagens
- [ ] Criar endpoints de CRUD completo
- [ ] Deploy em produção

---

## 📝 Licença

Este projeto está sob a licença MIT.

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

---

## 💬 Suporte

- 📧 Email: suporte@hotelfinder.com
- 📖 Docs: http://localhost:8000/docs
- 🐛 Issues: GitHub Issues

---

**Desenvolvido com ❤️ usando FastAPI**
