# 🚀 Guia de Instalação e Execução

## Pré-requisitos

Certifique-se de ter instalado:
- **Python 3.10+** - [Download](https://www.python.org/downloads/)
- **pip** (geralmente vem com Python)

## 📦 Instalação Passo a Passo

### 1. Verificar Instalação do Python

```bash
python --version
# ou
python3 --version
```

Deve retornar Python 3.10 ou superior.

### 2. Criar Ambiente Virtual

No diretório `Back-end`, execute:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4. Criar Dataset de Exemplo

```bash
python create_dataset.py
```

Isso criará o arquivo `dataset/hoteis.xlsx` com 15 hotéis de exemplo.

### 5. Iniciar o Servidor

**Opção 1: Usando uvicorn diretamente**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Opção 2: Usando o script Python**
```bash
python -m app.main
```

**Opção 3: Usando scripts prontos**

Windows:
```bash
run.bat
```

Linux/Mac:
```bash
chmod +x run.sh
./run.sh
```

## 🌐 Acessar a API

Após iniciar o servidor, acesse:

- **API Docs (Swagger)**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 📝 Endpoints Disponíveis

### Listar Hotéis
```bash
GET http://localhost:8000/api/v1/hotels
```

**Query Parameters:**
- `search` - Buscar por nome
- `cidade` - Filtrar por cidade
- `min_price` - Preço mínimo
- `max_price` - Preço máximo
- `min_rating` - Classificação mínima
- `limit` - Limite de resultados (padrão: 50)
- `offset` - Paginação

**Exemplo:**
```bash
curl "http://localhost:8000/api/v1/hotels?cidade=Lisboa&max_price=200"
```

### Obter Hotel por ID
```bash
GET http://localhost:8000/api/v1/hotels/{id}
```

**Exemplo:**
```bash
curl "http://localhost:8000/api/v1/hotels/1"
```

### Busca Rápida
```bash
GET http://localhost:8000/api/v1/hotels/search/query?q=Plaza
```

### Listar Cidades
```bash
GET http://localhost:8000/api/v1/hotels/filters/cities
```

### Faixa de Preços
```bash
GET http://localhost:8000/api/v1/hotels/filters/price-range
```

### Estatísticas
```bash
GET http://localhost:8000/api/v1/hotels/stats/overview
```

## 🧪 Testar a API

### Usando curl

```bash
# Buscar todos os hotéis
curl http://localhost:8000/api/v1/hotels

# Buscar hotel específico
curl http://localhost:8000/api/v1/hotels/1

# Buscar com filtros
curl "http://localhost:8000/api/v1/hotels?cidade=São%20Paulo&min_price=100&max_price=300"

# Busca rápida
curl "http://localhost:8000/api/v1/hotels/search/query?q=beach"
```

### Usando Python requests

```python
import requests

# Buscar hotéis
response = requests.get('http://localhost:8000/api/v1/hotels')
hotels = response.json()
print(f"Total: {hotels['total']}")
print(f"Hotéis: {hotels['results']}")

# Buscar por cidade
response = requests.get(
    'http://localhost:8000/api/v1/hotels',
    params={'cidade': 'Lisboa', 'max_price': 200}
)
print(response.json())
```

### Usando JavaScript fetch

```javascript
// Buscar hotéis
fetch('http://localhost:8000/api/v1/hotels')
  .then(response => response.json())
  .then(data => {
    console.log('Total:', data.total);
    console.log('Hotéis:', data.results);
  });

// Buscar com filtros
fetch('http://localhost:8000/api/v1/hotels?cidade=Lisboa&max_price=200')
  .then(response => response.json())
  .then(data => console.log(data));
```

## 🔧 Configuração Avançada

### Variáveis de Ambiente

Edite o arquivo `.env` para customizar:

```env
# Porta do servidor
PORT=8000

# Habilitar debug
DEBUG=True

# Configurar CORS
BACKEND_CORS_ORIGINS=["http://localhost:3000","http://localhost:3001"]

# Cache
CACHE_ENABLED=True
CACHE_TTL=3600
```

### Adicionar Mais Dados

Para adicionar mais hotéis, edite o arquivo Excel:
1. Abra `dataset/hoteis.xlsx` no Excel ou LibreOffice
2. Adicione novas linhas com as colunas obrigatórias:
   - `id` - ID único
   - `nome` - Nome do hotel
   - `endereco` - Endereço completo
   - `cidade` - Cidade
   - `preco_diaria` - Preço da diária
3. Salve o arquivo
4. Reinicie o servidor ou limpe o cache

## ❗ Troubleshooting

### Erro: Port already in use
```bash
# Mudar a porta no .env ou usar:
uvicorn app.main:app --reload --port 8001
```

### Erro: Dataset not found
```bash
# Criar o dataset:
python create_dataset.py
```

### Erro: Module not found
```bash
# Reinstalar dependências:
pip install -r requirements.txt
```

### Limpar Cache
```python
# No código Python
from app.utils import clear_cache
clear_cache()
```

## 📚 Documentação Adicional

- **FastAPI**: https://fastapi.tiangolo.com
- **Pydantic**: https://docs.pydantic.dev
- **Pandas**: https://pandas.pydata.org/docs
- **Uvicorn**: https://www.uvicorn.org

## 🎯 Próximos Passos

1. Integrar com o frontend Next.js
2. Adicionar autenticação
3. Migrar de XLSX para PostgreSQL/MySQL
4. Implementar cache Redis
5. Adicionar testes automatizados
6. Deploy em produção (Heroku, AWS, etc.)

## 🤝 Suporte

Em caso de problemas, verifique:
1. Logs do servidor no terminal
2. Documentação em http://localhost:8000/docs
3. Arquivo de configuração `.env`
