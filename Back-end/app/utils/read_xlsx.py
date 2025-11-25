"""
Utility functions for reading and processing XLSX files.
"""
import os
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import pandas as pd
from pathlib import Path


# Simple in-memory cache
_cache: Dict[str, tuple[pd.DataFrame, datetime]] = {}


def read_xlsx(
    file_path: str,
    use_cache: bool = True,
    cache_ttl: int = 3600
) -> pd.DataFrame:
    """
    Read XLSX file and return as pandas DataFrame with optional caching.
    
    Args:
        file_path: Path to the XLSX file
        use_cache: Whether to use cache (default: True)
        cache_ttl: Cache time-to-live in seconds (default: 3600)
    
    Returns:
        pd.DataFrame: Data from XLSX file
    
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If file is invalid
    """
    # Convert to absolute path
    abs_path = os.path.abspath(file_path)
    
    # Check if file exists
    if not os.path.exists(abs_path):
        raise FileNotFoundError(f"Dataset file not found: {abs_path}")
    
    # Check cache
    if use_cache and abs_path in _cache:
        cached_df, cached_time = _cache[abs_path]
        if datetime.now() - cached_time < timedelta(seconds=cache_ttl):
            return cached_df.copy()
    
    try:
        # Read XLSX file
        df = pd.read_excel(abs_path, engine='openpyxl')
        
        # Validate required columns
        required_columns = ['nome', 'endereco', 'preco_diaria']
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise ValueError(f"Missing required columns: {missing_columns}")
        
        # Ensure ID column exists
        if 'id' not in df.columns:
            df['id'] = range(1, len(df) + 1)
        
        # Clean data
        df = df.fillna({
            'cidade': 'Não especificado',
            'estado': '',
            'pais': 'Brasil',
            'classificacao': 0.0,
            'descricao': ''
        })
        
        # Cache the result
        if use_cache:
            _cache[abs_path] = (df.copy(), datetime.now())
        
        return df
    
    except Exception as e:
        raise ValueError(f"Error reading XLSX file: {str(e)}")


def clear_cache(file_path: Optional[str] = None) -> None:
    """
    Clear the cache.
    
    Args:
        file_path: Specific file to clear from cache. If None, clears all.
    """
    global _cache
    if file_path:
        abs_path = os.path.abspath(file_path)
        _cache.pop(abs_path, None)
    else:
        _cache.clear()


def dataframe_to_dict_list(df: pd.DataFrame) -> List[Dict]:
    """
    Convert pandas DataFrame to list of dictionaries.
    
    Args:
        df: Pandas DataFrame
    
    Returns:
        List[Dict]: List of records as dictionaries
    """
    # Replace NaN with None
    df = df.where(pd.notnull(df), None)
    return df.to_dict('records')


def validate_xlsx_schema(file_path: str) -> tuple[bool, Optional[str]]:
    """
    Validate if XLSX file has the correct schema.
    
    Args:
        file_path: Path to XLSX file
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    try:
        df = pd.read_excel(file_path, engine='openpyxl')
        
        required_columns = ['nome', 'endereco', 'preco_diaria']
        missing = [col for col in required_columns if col not in df.columns]
        
        if missing:
            return False, f"Missing columns: {', '.join(missing)}"
        
        return True, None
    
    except Exception as e:
        return False, str(e)
