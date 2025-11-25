# 📚 Exemplos de Uso da API

## 🔍 Exemplos de Requisições

### 1. Buscar Todos os Hotéis

```bash
curl http://localhost:8000/api/v1/hotels
```

**Resposta:**
```json
{
  "total": 15,
  "results": [
    {
      "id": 1,
      "nome": "Hotel Plaza Lisboa",
      "endereco": "Rua das Flores, 123",
      "cidade": "Lisboa",
      "estado": "Lisboa",
      "pais": "Portugal",
      "preco_diaria": 150.0,
      "classificacao": 4.5,
      "descricao": "Hotel moderno no centro histórico de Lisboa"
    },
    ...
  ]
}
```

### 2. Buscar por Cidade

```bash
curl "http://localhost:8000/api/v1/hotels?cidade=Lisboa"
```

### 3. Filtrar por Preço

```bash
curl "http://localhost:8000/api/v1/hotels?min_price=100&max_price=200"
```

### 4. Buscar por Nome

```bash
curl "http://localhost:8000/api/v1/hotels?search=Plaza"
```

### 5. Múltiplos Filtros

```bash
curl "http://localhost:8000/api/v1/hotels?cidade=São Paulo&max_price=250&min_rating=4.0"
```

### 6. Paginação

```bash
# Primeiros 10 resultados
curl "http://localhost:8000/api/v1/hotels?limit=10&offset=0"

# Próximos 10 resultados
curl "http://localhost:8000/api/v1/hotels?limit=10&offset=10"
```

### 7. Hotel Específico

```bash
curl http://localhost:8000/api/v1/hotels/1
```

**Resposta:**
```json
{
  "id": 1,
  "nome": "Hotel Plaza Lisboa",
  "endereco": "Rua das Flores, 123",
  "cidade": "Lisboa",
  "estado": "Lisboa",
  "pais": "Portugal",
  "preco_diaria": 150.0,
  "classificacao": 4.5,
  "descricao": "Hotel moderno no centro histórico de Lisboa"
}
```

### 8. Busca Rápida

```bash
curl "http://localhost:8000/api/v1/hotels/search/query?q=beach"
```

### 9. Listar Cidades

```bash
curl http://localhost:8000/api/v1/hotels/filters/cities
```

**Resposta:**
```json
[
  "Belo Horizonte",
  "Brasília",
  "Curitiba",
  "Florianópolis",
  "Lisboa",
  ...
]
```

### 10. Faixa de Preços

```bash
curl http://localhost:8000/api/v1/hotels/filters/price-range
```

**Resposta:**
```json
{
  "min": 120.0,
  "max": 450.0
}
```

### 11. Estatísticas

```bash
curl http://localhost:8000/api/v1/hotels/stats/overview
```

**Resposta:**
```json
{
  "total_hotels": 15,
  "total_cities": 13,
  "avg_price": 195.67,
  "min_price": 120.0,
  "max_price": 450.0,
  "avg_rating": 4.3
}
```

## 🐍 Exemplos Python

### Usando requests

```python
import requests

# Base URL
BASE_URL = "http://localhost:8000/api/v1"

# 1. Buscar todos os hotéis
response = requests.get(f"{BASE_URL}/hotels")
data = response.json()
print(f"Total de hotéis: {data['total']}")
print(f"Hotéis: {data['results']}")

# 2. Buscar com filtros
params = {
    "cidade": "Lisboa",
    "max_price": 200,
    "min_rating": 4.0
}
response = requests.get(f"{BASE_URL}/hotels", params=params)
hoteis = response.json()

# 3. Buscar hotel específico
hotel_id = 1
response = requests.get(f"{BASE_URL}/hotels/{hotel_id}")
hotel = response.json()
print(f"Hotel: {hotel['nome']}")
print(f"Preço: R$ {hotel['preco_diaria']}")

# 4. Busca rápida
query = "beach"
response = requests.get(f"{BASE_URL}/hotels/search/query", params={"q": query})
resultados = response.json()

# 5. Listar cidades
response = requests.get(f"{BASE_URL}/hotels/filters/cities")
cidades = response.json()
print(f"Cidades disponíveis: {', '.join(cidades)}")

# 6. Estatísticas
response = requests.get(f"{BASE_URL}/hotels/stats/overview")
stats = response.json()
print(f"Total: {stats['total_hotels']} hotéis")
print(f"Preço médio: R$ {stats['avg_price']:.2f}")
```

### Usando httpx (async)

```python
import httpx
import asyncio

async def buscar_hoteis():
    async with httpx.AsyncClient() as client:
        # Buscar hotéis
        response = await client.get("http://localhost:8000/api/v1/hotels")
        data = response.json()
        return data

# Executar
hoteis = asyncio.run(buscar_hoteis())
```

## 🌐 Exemplos JavaScript/TypeScript

### Usando Fetch API

```javascript
// 1. Buscar todos os hotéis
fetch('http://localhost:8000/api/v1/hotels')
  .then(response => response.json())
  .then(data => {
    console.log(`Total: ${data.total}`);
    console.log(data.results);
  });

// 2. Buscar com filtros
const params = new URLSearchParams({
  cidade: 'Lisboa',
  max_price: '200',
  min_rating: '4.0'
});

fetch(`http://localhost:8000/api/v1/hotels?${params}`)
  .then(response => response.json())
  .then(data => console.log(data));

// 3. Buscar hotel específico
fetch('http://localhost:8000/api/v1/hotels/1')
  .then(response => response.json())
  .then(hotel => {
    console.log(`Nome: ${hotel.nome}`);
    console.log(`Preço: R$ ${hotel.preco_diaria}`);
  });

// 4. Busca rápida
fetch('http://localhost:8000/api/v1/hotels/search/query?q=beach')
  .then(response => response.json())
  .then(data => console.log(data));
```

### Usando Axios

```javascript
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api/v1'
});

// 1. Buscar hotéis
const { data } = await api.get('/hotels');
console.log(data);

// 2. Com filtros
const filtered = await api.get('/hotels', {
  params: {
    cidade: 'Lisboa',
    max_price: 200
  }
});

// 3. Hotel específico
const hotel = await api.get('/hotels/1');
console.log(hotel.data);

// 4. Busca
const search = await api.get('/hotels/search/query', {
  params: { q: 'beach' }
});
```

### React Hook Completo

```typescript
import { useState, useEffect } from 'react';

interface Hotel {
  id: number;
  nome: string;
  endereco: string;
  cidade: string;
  preco_diaria: number;
  classificacao?: number;
}

function useHotels(cidade?: string) {
  const [hotels, setHotels] = useState<Hotel[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);

  useEffect(() => {
    async function fetchHotels() {
      try {
        const url = new URL('http://localhost:8000/api/v1/hotels');
        if (cidade) {
          url.searchParams.append('cidade', cidade);
        }

        const response = await fetch(url.toString());
        if (!response.ok) throw new Error('Erro ao buscar hotéis');
        
        const data = await response.json();
        setHotels(data.results);
      } catch (err) {
        setError(err as Error);
      } finally {
        setLoading(false);
      }
    }

    fetchHotels();
  }, [cidade]);

  return { hotels, loading, error };
}

// Usar no componente
function HotelList() {
  const { hotels, loading, error } = useHotels('Lisboa');

  if (loading) return <div>Carregando...</div>;
  if (error) return <div>Erro: {error.message}</div>;

  return (
    <div>
      {hotels.map(hotel => (
        <div key={hotel.id}>
          <h3>{hotel.nome}</h3>
          <p>{hotel.cidade}</p>
          <p>R$ {hotel.preco_diaria}</p>
        </div>
      ))}
    </div>
  );
}
```

## 🧪 Testando com Postman

1. Importe esta collection:

```json
{
  "info": {
    "name": "Hotel Finder API",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "Get All Hotels",
      "request": {
        "method": "GET",
        "url": "http://localhost:8000/api/v1/hotels"
      }
    },
    {
      "name": "Get Hotel by ID",
      "request": {
        "method": "GET",
        "url": "http://localhost:8000/api/v1/hotels/1"
      }
    },
    {
      "name": "Search Hotels",
      "request": {
        "method": "GET",
        "url": {
          "raw": "http://localhost:8000/api/v1/hotels?cidade=Lisboa&max_price=200",
          "query": [
            {"key": "cidade", "value": "Lisboa"},
            {"key": "max_price", "value": "200"}
          ]
        }
      }
    }
  ]
}
```

## 💡 Dicas de Uso

### Debounce em Buscas

```javascript
// Implementar debounce para evitar muitas requisições
let timeoutId;
const searchInput = document.getElementById('search');

searchInput.addEventListener('input', (e) => {
  clearTimeout(timeoutId);
  
  timeoutId = setTimeout(() => {
    fetch(`http://localhost:8000/api/v1/hotels/search/query?q=${e.target.value}`)
      .then(res => res.json())
      .then(data => updateResults(data));
  }, 300);
});
```

### Error Handling

```javascript
async function fetchHotels() {
  try {
    const response = await fetch('http://localhost:8000/api/v1/hotels');
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const data = await response.json();
    return data;
  } catch (error) {
    console.error('Erro ao buscar hotéis:', error);
    // Mostrar mensagem ao usuário
  }
}
```

### Carregar mais resultados

```javascript
let offset = 0;
const limit = 10;

async function loadMore() {
  const response = await fetch(
    `http://localhost:8000/api/v1/hotels?limit=${limit}&offset=${offset}`
  );
  const data = await response.json();
  
  // Adicionar aos resultados existentes
  appendHotels(data.results);
  
  offset += limit;
}
```

## 📊 Casos de Uso Comuns

### 1. Página de Listagem
```javascript
// Buscar hotéis com paginação
GET /api/v1/hotels?limit=20&offset=0
```

### 2. Página de Detalhes
```javascript
// Buscar hotel específico
GET /api/v1/hotels/1
```

### 3. Filtro de Busca
```javascript
// Filtros combinados
GET /api/v1/hotels?cidade=Lisboa&min_price=100&max_price=300&min_rating=4
```

### 4. Autocomplete
```javascript
// Busca rápida para autocomplete
GET /api/v1/hotels/search/query?q=pla&limit=5
```

### 5. Dropdown de Cidades
```javascript
// Popular dropdown
GET /api/v1/hotels/filters/cities
```

### 6. Range de Preços
```javascript
// Obter min/max para slider
GET /api/v1/hotels/filters/price-range
```
