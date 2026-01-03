"""
Query caching service for faster responses
Caches frequently asked questions to skip vector search and LLM generation
"""
from typing import Dict, Any, Optional
from functools import lru_cache
from datetime import datetime, timedelta
import hashlib
import json
from backend.utils.logger import setup_logger

logger = setup_logger("query_cache")


class QueryCache:
    """In-memory LRU cache for query responses"""
    
    def __init__(self, max_size: int = 100, ttl_seconds: int = 3600):
        """
        Initialize query cache
        
        Args:
            max_size: Maximum number of cached queries
            ttl_seconds: Time to live for cached responses (default 1 hour)
        """
        self.max_size = max_size
        self.ttl = timedelta(seconds=ttl_seconds)
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.access_order = []  # For LRU tracking
        logger.info(f"Query cache initialized: max_size={max_size}, ttl={ttl_seconds}s")
    
    def _normalize_query(self, query: str) -> str:
        """
        Normalize query for consistent cache keys
        
        Args:
            query: User query
            
        Returns:
            Normalized query string
        """
        # Convert to lowercase, strip whitespace, remove extra spaces
        normalized = ' '.join(query.lower().strip().split())
        return normalized
    
    def _get_cache_key(self, query: str) -> str:
        """
        Generate cache key from query
        
        Args:
            query: User query
            
        Returns:
            Cache key (hash)
        """
        normalized = self._normalize_query(query)
        return hashlib.md5(normalized.encode()).hexdigest()
    
    def get(self, query: str) -> Optional[Dict[str, Any]]:
        """
        Get cached response for query
        
        Args:
            query: User query
            
        Returns:
            Cached response or None if not found/expired
        """
        cache_key = self._get_cache_key(query)
        
        if cache_key not in self.cache:
            logger.debug(f"Cache miss for query: {query[:50]}...")
            return None
        
        cached_item = self.cache[cache_key]
        
        # Check if expired
        if datetime.now() > cached_item['expires_at']:
            logger.debug(f"Cache expired for query: {query[:50]}...")
            del self.cache[cache_key]
            if cache_key in self.access_order:
                self.access_order.remove(cache_key)
            return None
        
        # Update access order (LRU)
        if cache_key in self.access_order:
            self.access_order.remove(cache_key)
        self.access_order.append(cache_key)
        
        logger.info(f"Cache hit for query: {query[:50]}...")
        return cached_item['data']
    
    def set(self, query: str, response: str, sources: list):
        """
        Cache a query response
        
        Args:
            query: User query
            response: Generated response
            sources: List of sources used
        """
        cache_key = self._get_cache_key(query)
        
        # Enforce max size (LRU eviction)
        while len(self.cache) >= self.max_size:
            if self.access_order:
                oldest_key = self.access_order.pop(0)
                if oldest_key in self.cache:
                    del self.cache[oldest_key]
                    logger.debug(f"Evicted oldest cache entry")
        
        # Store in cache
        self.cache[cache_key] = {
            'data': {
                'response': response,
                'sources': sources
            },
            'expires_at': datetime.now() + self.ttl,
            'cached_at': datetime.now()
        }
        
        self.access_order.append(cache_key)
        logger.debug(f"Cached response for query: {query[:50]}... (total cached: {len(self.cache)})")
    
    def clear(self):
        """Clear all cached entries"""
        self.cache.clear()
        self.access_order.clear()
        logger.info("Cache cleared")
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get cache statistics
        
        Returns:
            Cache statistics dictionary
        """
        return {
            'size': len(self.cache),
            'max_size': self.max_size,
            'ttl_seconds': self.ttl.total_seconds()
        }


# Global singleton instance
_query_cache = None


def get_query_cache(max_size: int = 100, ttl_seconds: int = 3600) -> QueryCache:
    """
    Get query cache instance
    
    Args:
        max_size: Maximum cache size
        ttl_seconds: Time to live in seconds
        
    Returns:
        QueryCache instance
    """
    global _query_cache
    if _query_cache is None:
        _query_cache = QueryCache(max_size=max_size, ttl_seconds=ttl_seconds)
    return _query_cache
