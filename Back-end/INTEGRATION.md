# 🔌 Guia de Integração Frontend ↔ Backend

Este guia mostra como integrar o frontend Next.js com a API FastAPI.

## 📋 Configuração Inicial

### 1. Variáveis de Ambiente (Frontend)

Crie/edite `.env.local` no diretório do frontend:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_API_V1=/api/v1
```

### 2. Cliente API (TypeScript)

Crie `src/lib/api.ts`:

```typescript
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
const API_V1 = process.env.NEXT_PUBLIC_API_V1 || '/api/v1';

export const API_ENDPOINTS = {
  hotels: `${API_BASE_URL}${API_V1}/hotels`,
  hotelById: (id: number) => `${API_BASE_URL}${API_V1}/hotels/${id}`,
  search: `${API_BASE_URL}${API_V1}/hotels/search/query`,
  cities: `${API_BASE_URL}${API_V1}/hotels/filters/cities`,
  priceRange: `${API_BASE_URL}${API_V1}/hotels/filters/price-range`,
  stats: `${API_BASE_URL}${API_V1}/hotels/stats/overview`,
};

// Interface para Hotel
export interface Hotel {
  id: number;
  nome: string;
  endereco: string;
  cidade: string;
  estado?: string;
  pais?: string;
  preco_diaria: number;
  classificacao?: number;
  descricao?: string;
}

// Interface para resposta de hotéis
export interface HotelsResponse {
  total: number;
  results: Hotel[];
}

// Parâmetros de busca
export interface SearchParams {
  search?: string;
  cidade?: string;
  min_price?: number;
  max_price?: number;
  min_rating?: number;
  limit?: number;
  offset?: number;
}

// Cliente API
class ApiClient {
  private baseUrl: string;

  constructor(baseUrl: string = API_BASE_URL) {
    this.baseUrl = baseUrl;
  }

  async get<T>(url: string): Promise<T> {
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    return response.json();
  }

  async getHotels(params?: SearchParams): Promise<HotelsResponse> {
    const searchParams = new URLSearchParams();
    
    if (params) {
      Object.entries(params).forEach(([key, value]) => {
        if (value !== undefined && value !== null) {
          searchParams.append(key, String(value));
        }
      });
    }

    const url = `${API_ENDPOINTS.hotels}?${searchParams}`;
    return this.get<HotelsResponse>(url);
  }

  async getHotelById(id: number): Promise<Hotel> {
    return this.get<Hotel>(API_ENDPOINTS.hotelById(id));
  }

  async searchHotels(query: string, limit: number = 10): Promise<HotelsResponse> {
    const url = `${API_ENDPOINTS.search}?q=${encodeURIComponent(query)}&limit=${limit}`;
    return this.get<HotelsResponse>(url);
  }

  async getCities(): Promise<string[]> {
    return this.get<string[]>(API_ENDPOINTS.cities);
  }

  async getPriceRange(): Promise<{ min: number; max: number }> {
    return this.get<{ min: number; max: number }>(API_ENDPOINTS.priceRange);
  }

  async getStats(): Promise<any> {
    return this.get<any>(API_ENDPOINTS.stats);
  }
}

export const apiClient = new ApiClient();
```

## 🎣 Hooks Personalizados

### 3. Hook para buscar hotéis

Crie `src/hooks/useHotels.ts`:

```typescript
'use client';

import { useState, useEffect } from 'react';
import { apiClient, Hotel, SearchParams } from '@/lib/api';

export function useHotels(params?: SearchParams) {
  const [hotels, setHotels] = useState<Hotel[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);

  useEffect(() => {
    async function fetchHotels() {
      try {
        setLoading(true);
        const response = await apiClient.getHotels(params);
        setHotels(response.results);
        setTotal(response.total);
        setError(null);
      } catch (err) {
        setError(err as Error);
      } finally {
        setLoading(false);
      }
    }

    fetchHotels();
  }, [JSON.stringify(params)]);

  return { hotels, total, loading, error };
}
```

### 4. Hook para busca em tempo real

Crie `src/hooks/useSearch.ts`:

```typescript
'use client';

import { useState, useEffect, useCallback } from 'react';
import { apiClient, Hotel } from '@/lib/api';
import { debounce } from 'lodash'; // ou implemente seu próprio debounce

export function useSearch() {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState<Hotel[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<Error | null>(null);

  const searchHotels = useCallback(
    debounce(async (searchQuery: string) => {
      if (searchQuery.length < 2) {
        setResults([]);
        return;
      }

      try {
        setLoading(true);
        const response = await apiClient.searchHotels(searchQuery);
        setResults(response.results);
        setError(null);
      } catch (err) {
        setError(err as Error);
        setResults([]);
      } finally {
        setLoading(false);
      }
    }, 300),
    []
  );

  useEffect(() => {
    searchHotels(query);
  }, [query, searchHotels]);

  return { query, setQuery, results, loading, error };
}
```

## 🧩 Componentes de Exemplo

### 5. Componente de Lista de Hotéis

```typescript
'use client';

import { useHotels } from '@/hooks/useHotels';

export default function HotelList() {
  const { hotels, total, loading, error } = useHotels();

  if (loading) return <div>Carregando...</div>;
  if (error) return <div>Erro: {error.message}</div>;

  return (
    <div>
      <h2>Hotéis Encontrados: {total}</h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {hotels.map((hotel) => (
          <div key={hotel.id} className="border p-4 rounded">
            <h3 className="font-bold">{hotel.nome}</h3>
            <p>{hotel.endereco}</p>
            <p>{hotel.cidade}</p>
            <p className="text-lg font-semibold">
              R$ {hotel.preco_diaria.toFixed(2)}
            </p>
            {hotel.classificacao && (
              <p>⭐ {hotel.classificacao.toFixed(1)}</p>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
```

### 6. Componente de Busca

```typescript
'use client';

import { useSearch } from '@/hooks/useSearch';

export default function SearchBar() {
  const { query, setQuery, results, loading } = useSearch();

  return (
    <div className="relative">
      <input
        type="text"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Buscar hotéis..."
        className="w-full p-2 border rounded"
      />
      
      {loading && <div>Buscando...</div>}
      
      {results.length > 0 && (
        <div className="absolute w-full bg-white border mt-1 rounded shadow-lg">
          {results.map((hotel) => (
            <div
              key={hotel.id}
              className="p-2 hover:bg-gray-100 cursor-pointer"
            >
              <div className="font-bold">{hotel.nome}</div>
              <div className="text-sm text-gray-600">{hotel.cidade}</div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
```

### 7. Componente com Filtros

```typescript
'use client';

import { useState } from 'react';
import { useHotels } from '@/hooks/useHotels';

export default function HotelListWithFilters() {
  const [filters, setFilters] = useState({
    cidade: '',
    min_price: undefined,
    max_price: undefined,
    min_rating: undefined,
  });

  const { hotels, total, loading } = useHotels(filters);

  return (
    <div>
      {/* Filtros */}
      <div className="mb-4 flex gap-4">
        <input
          type="text"
          placeholder="Cidade"
          value={filters.cidade}
          onChange={(e) => setFilters({ ...filters, cidade: e.target.value })}
          className="border p-2 rounded"
        />
        
        <input
          type="number"
          placeholder="Preço mínimo"
          onChange={(e) => setFilters({
            ...filters,
            min_price: e.target.value ? Number(e.target.value) : undefined
          })}
          className="border p-2 rounded"
        />
        
        <input
          type="number"
          placeholder="Preço máximo"
          onChange={(e) => setFilters({
            ...filters,
            max_price: e.target.value ? Number(e.target.value) : undefined
          })}
          className="border p-2 rounded"
        />
      </div>

      {/* Lista */}
      {loading ? (
        <div>Carregando...</div>
      ) : (
        <div>
          <p>Total: {total} hotéis</p>
          {/* Renderizar lista de hotéis */}
        </div>
      )}
    </div>
  );
}
```

## 🔄 Exemplo de Requisições

### Fetch API

```typescript
// Buscar todos os hotéis
fetch('http://localhost:8000/api/v1/hotels')
  .then(res => res.json())
  .then(data => console.log(data));

// Buscar com filtros
fetch('http://localhost:8000/api/v1/hotels?cidade=Lisboa&max_price=200')
  .then(res => res.json())
  .then(data => console.log(data));

// Buscar hotel específico
fetch('http://localhost:8000/api/v1/hotels/1')
  .then(res => res.json())
  .then(hotel => console.log(hotel));
```

### Axios

```typescript
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api/v1',
});

// Buscar hotéis
const { data } = await api.get('/hotels', {
  params: {
    cidade: 'Lisboa',
    max_price: 200,
  },
});

// Buscar hotel por ID
const hotel = await api.get('/hotels/1');
```

## 🚀 Próximos Passos

1. Implementar paginação completa
2. Adicionar loading states
3. Implementar error boundaries
4. Adicionar cache (SWR ou React Query)
5. Implementar filtros avançados
6. Adicionar animações
7. Implementar modo escuro
8. Otimizar performance

## 📚 Recursos Adicionais

- [Next.js Data Fetching](https://nextjs.org/docs/app/building-your-application/data-fetching)
- [SWR Documentation](https://swr.vercel.app/)
- [React Query](https://tanstack.com/query)
