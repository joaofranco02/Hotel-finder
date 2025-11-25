"""
Hotels service - Business logic for hotel operations.
"""
from typing import Dict, List, Optional
import pandas as pd
from app.utils.read_xlsx import read_xlsx, dataframe_to_dict_list
from app.utils.formatters import format_hotels_list, format_hotel_response
from app.core.config import get_settings


class HotelsService:
    """Service class for hotel operations."""
    
    def __init__(self):
        """Initialize the service."""
        self.settings = get_settings()
        self.dataset_path = self.settings.DATASET_PATH
    
    def _load_data(self) -> pd.DataFrame:
        """
        Load hotel data from XLSX file.
        
        Returns:
            pd.DataFrame: Hotel data
        """
        return read_xlsx(
            self.dataset_path,
            use_cache=self.settings.CACHE_ENABLED,
            cache_ttl=self.settings.CACHE_TTL
        )
    
    def get_all_hotels(
        self,
        search: Optional[str] = None,
        cidade: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
        min_rating: Optional[float] = None,
        limit: int = 50,
        offset: int = 0
    ) -> Dict:
        """
        Get all hotels with optional filters.
        
        Args:
            search: Search term for hotel name
            cidade: Filter by city
            min_price: Minimum price filter
            max_price: Maximum price filter
            min_rating: Minimum rating filter
            limit: Maximum number of results
            offset: Number of results to skip
        
        Returns:
            Dict with total count and results
        """
        df = self._load_data()
        
        # Apply filters
        if search:
            mask = df['nome'].str.contains(search, case=False, na=False)
            df = df[mask]
        
        if cidade:
            mask = df['cidade'].str.contains(cidade, case=False, na=False)
            df = df[mask]
        
        if min_price is not None:
            df = df[df['preco_diaria'] >= min_price]
        
        if max_price is not None:
            df = df[df['preco_diaria'] <= max_price]
        
        if min_rating is not None:
            df = df[df['classificacao'] >= min_rating]
        
        # Get total count before pagination
        total = len(df)
        
        # Apply pagination
        df = df.iloc[offset:offset + limit]
        
        # Convert to dict list and format
        results = dataframe_to_dict_list(df)
        results = format_hotels_list(results)
        
        return {
            "total": total,
            "results": results
        }
    
    def get_hotel_by_id(self, hotel_id: int) -> Optional[Dict]:
        """
        Get a specific hotel by ID.
        
        Args:
            hotel_id: Hotel ID
        
        Returns:
            Hotel data or None if not found
        """
        df = self._load_data()
        
        # Filter by ID
        hotel_df = df[df['id'] == hotel_id]
        
        if hotel_df.empty:
            return None
        
        # Convert to dict and format
        hotel_dict = hotel_df.iloc[0].to_dict()
        return format_hotel_response(hotel_dict)
    
    def get_cities(self) -> List[str]:
        """
        Get list of unique cities.
        
        Returns:
            List of city names
        """
        df = self._load_data()
        cities = df['cidade'].unique().tolist()
        return sorted([c for c in cities if c and c != 'Não especificado'])
    
    def get_price_range(self) -> Dict[str, float]:
        """
        Get minimum and maximum prices.
        
        Returns:
            Dict with min and max prices
        """
        df = self._load_data()
        return {
            "min": float(df['preco_diaria'].min()),
            "max": float(df['preco_diaria'].max())
        }
    
    def search_hotels(
        self,
        query: str,
        limit: int = 10
    ) -> List[Dict]:
        """
        Search hotels by name, city, or address.
        
        Args:
            query: Search query
            limit: Maximum number of results
        
        Returns:
            List of matching hotels
        """
        df = self._load_data()
        
        # Search in multiple fields
        mask = (
            df['nome'].str.contains(query, case=False, na=False) |
            df['cidade'].str.contains(query, case=False, na=False) |
            df['endereco'].str.contains(query, case=False, na=False)
        )
        
        df = df[mask].head(limit)
        
        results = dataframe_to_dict_list(df)
        return format_hotels_list(results)
    
    def get_stats(self) -> Dict:
        """
        Get dataset statistics.
        
        Returns:
            Dict with statistics
        """
        df = self._load_data()
        
        return {
            "total_hotels": len(df),
            "total_cities": df['cidade'].nunique(),
            "avg_price": float(df['preco_diaria'].mean()),
            "min_price": float(df['preco_diaria'].min()),
            "max_price": float(df['preco_diaria'].max()),
            "avg_rating": float(df['classificacao'].mean()) if 'classificacao' in df.columns else 0.0
        }


# Singleton instance
_hotels_service: Optional[HotelsService] = None


def get_hotels_service() -> HotelsService:
    """
    Get or create hotels service instance.
    
    Returns:
        HotelsService: Service instance
    """
    global _hotels_service
    if _hotels_service is None:
        _hotels_service = HotelsService()
    return _hotels_service
