"""
Hotels endpoints - API routes for hotel operations.
"""
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from app.models.hotel import Hotel
from app.models.response import HotelsResponse, ErrorResponse
from app.services.hotels_service import HotelsService
from app.api.deps import get_service

router = APIRouter()


@router.get(
    "/",
    response_model=HotelsResponse,
    summary="Listar hotéis",
    description="Buscar e filtrar hotéis com opções de paginação",
    tags=["hotels"]
)
async def get_hotels(
    search: Optional[str] = Query(None, description="Buscar por nome do hotel"),
    cidade: Optional[str] = Query(None, description="Filtrar por cidade"),
    min_price: Optional[float] = Query(None, ge=0, description="Preço mínimo da diária"),
    max_price: Optional[float] = Query(None, ge=0, description="Preço máximo da diária"),
    min_rating: Optional[float] = Query(None, ge=0, le=5, description="Classificação mínima"),
    limit: int = Query(50, ge=1, le=100, description="Número máximo de resultados"),
    offset: int = Query(0, ge=0, description="Número de resultados para pular"),
    service: HotelsService = Depends(get_service)
):
    """
    Buscar hotéis com filtros opcionais.
    
    **Parâmetros:**
    - **search**: Termo de busca para o nome do hotel
    - **cidade**: Filtrar por cidade específica
    - **min_price**: Preço mínimo da diária
    - **max_price**: Preço máximo da diária
    - **min_rating**: Classificação mínima (0-5 estrelas)
    - **limit**: Número máximo de resultados (padrão: 50, máximo: 100)
    - **offset**: Paginação - número de resultados para pular
    
    **Retorna:**
    - **total**: Total de hotéis encontrados
    - **results**: Lista de hotéis
    """
    try:
        result = service.get_all_hotels(
            search=search,
            cidade=cidade,
            min_price=min_price,
            max_price=max_price,
            min_rating=min_rating,
            limit=limit,
            offset=offset
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/{hotel_id}",
    response_model=Hotel,
    responses={404: {"model": ErrorResponse}},
    summary="Obter hotel por ID",
    description="Retorna os detalhes completos de um hotel específico",
    tags=["hotels"]
)
async def get_hotel(
    hotel_id: int,
    service: HotelsService = Depends(get_service)
):
    """
    Obter detalhes de um hotel específico por ID.
    
    **Parâmetros:**
    - **hotel_id**: ID único do hotel
    
    **Retorna:**
    - Dados completos do hotel incluindo nome, endereço, preço e classificação
    
    **Erros:**
    - **404**: Hotel não encontrado
    """
    hotel = service.get_hotel_by_id(hotel_id)
    
    if not hotel:
        raise HTTPException(
            status_code=404,
            detail=f"Hotel com ID {hotel_id} não encontrado"
        )
    
    return hotel


@router.get(
    "/search/query",
    response_model=HotelsResponse,
    summary="Busca rápida",
    description="Busca em nome, cidade e endereço simultaneamente",
    tags=["hotels"]
)
async def search_hotels(
    q: str = Query(..., min_length=2, description="Termo de busca"),
    limit: int = Query(10, ge=1, le=50, description="Número máximo de resultados"),
    service: HotelsService = Depends(get_service)
):
    """
    Busca rápida em múltiplos campos.
    
    Busca simultaneamente em:
    - Nome do hotel
    - Cidade
    - Endereço
    
    **Parâmetros:**
    - **q**: Termo de busca (mínimo 2 caracteres)
    - **limit**: Número máximo de resultados
    
    **Retorna:**
    - Lista de hotéis que correspondem à busca
    """
    try:
        results = service.search_hotels(query=q, limit=limit)
        return {
            "total": len(results),
            "results": results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/filters/cities",
    response_model=list,
    summary="Listar cidades",
    description="Retorna lista de cidades disponíveis",
    tags=["filters"]
)
async def get_cities(
    service: HotelsService = Depends(get_service)
):
    """
    Obter lista de cidades únicas disponíveis no dataset.
    
    **Retorna:**
    - Lista ordenada de nomes de cidades
    """
    try:
        return service.get_cities()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/filters/price-range",
    summary="Obter faixa de preços",
    description="Retorna o preço mínimo e máximo disponível",
    tags=["filters"]
)
async def get_price_range(
    service: HotelsService = Depends(get_service)
):
    """
    Obter faixa de preços disponíveis.
    
    **Retorna:**
    - **min**: Preço mínimo
    - **max**: Preço máximo
    """
    try:
        return service.get_price_range()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get(
    "/stats/overview",
    summary="Estatísticas gerais",
    description="Retorna estatísticas gerais do dataset",
    tags=["stats"]
)
async def get_stats(
    service: HotelsService = Depends(get_service)
):
    """
    Obter estatísticas gerais do dataset.
    
    **Retorna:**
    - Total de hotéis
    - Total de cidades
    - Preço médio, mínimo e máximo
    - Classificação média
    """
    try:
        return service.get_stats()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
