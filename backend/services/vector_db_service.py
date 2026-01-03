"""
Vector database service using ChromaDB
"""
import chromadb
from chromadb.config import Settings as ChromaSettings
from typing import List, Dict, Any, Optional
from datetime import datetime
from backend.config import settings
from backend.services.embedding_service import get_embedding_service
from backend.utils.logger import setup_logger

logger = setup_logger("vector_db_service")


class VectorDBService:
    """Service for vector database operations using ChromaDB"""
    
    _instance = None
    
    def __new__(cls):
        """Singleton pattern"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        """Initialize ChromaDB client"""
        if self._initialized:
            return
        
        logger.info(f"Initializing ChromaDB at: {settings.vector_db_path}")
        
        try:
            # Initialize ChromaDB with persistent storage
            self.client = chromadb.PersistentClient(
                path=settings.vector_db_path,
                settings=ChromaSettings(
                    anonymized_telemetry=False,  # Disable telemetry
                    allow_reset=True
                )
            )
            
            # Initialize embedding service
            self.embedding_service = get_embedding_service()
            
            # Create/get collections for different document types
            self.collections = {
                'notifications': self._get_or_create_collection('gtu_notifications'),
                'results': self._get_or_create_collection('gtu_results'),
                'admissions': self._get_or_create_collection('gtu_admissions'),
                'general': self._get_or_create_collection('gtu_general')
            }
            
            logger.info("ChromaDB initialized successfully")
            self._initialized = True
            
        except Exception as e:
            logger.error(f"Failed to initialize ChromaDB: {e}")
            raise
    
    def _get_or_create_collection(self, name: str):
        """Get or create a collection"""
        try:
            return self.client.get_or_create_collection(
                name=name,
                metadata={"description": f"GTU {name} documents"}
            )
        except Exception as e:
            logger.error(f"Error creating collection {name}: {e}")
            raise
    
    def add_documents(
        self,
        documents: List[Dict[str, Any]],
        category: str = 'general'
    ) -> int:
        """
        Add documents to vector database
        
        Args:
            documents: List of documents with 'text' and 'metadata'
            category: Collection category (notifications, results, admissions, general)
            
        Returns:
            Number of documents added
        """
        if not documents:
            return 0
        
        collection_name = category if category in self.collections else 'general'
        collection = self.collections[collection_name]
        
        try:
            # Prepare data for ChromaDB
            texts = [doc['text'] for doc in documents]
            ids = [f"{category}_{i}_{hash(doc['text'])}" for i, doc in enumerate(documents)]
            metadatas = [doc.get('metadata', {}) for doc in documents]
            
            # Add timestamp to metadata
            for metadata in metadatas:
                if 'indexed_at' not in metadata:
                    metadata['indexed_at'] = datetime.now().isoformat()
            
            # Generate embeddings
            logger.info(f"Generating embeddings for {len(texts)} documents")
            embeddings = self.embedding_service.embed_documents(texts)
            
            # Add to collection
            collection.add(
                embeddings=embeddings,
                documents=texts,
                metadatas=metadatas,
                ids=ids
            )
            
            logger.info(f"Added {len(documents)} documents to {collection_name} collection")
            return len(documents)
            
        except Exception as e:
            logger.error(f"Error adding documents to vector DB: {e}")
            raise
    
    def search(
        self,
        query: str,
        category: Optional[str] = None,
        n_results: int = 3,
        metadata_filter: Optional[Dict[str, Any]] = None,
        distance_threshold: float = 2.0  # Increased from 0.8 - was too strict!
    ) -> List[Dict[str, Any]]:
        """
        Semantic search in vector database
        
        Args:
            query: Search query
            category: Optional collection to search (or search all)
            n_results: Number of results to return (default 3 for speed)
            metadata_filter: Optional metadata filters
            distance_threshold: Maximum distance for results (lower = more similar)
            
        Returns:
            List of search results with documents and metadata
        """
        try:
            # Generate query embedding
            query_embedding = self.embedding_service.embed_text(query)
            
            # Determine which collections to search
            if category and category in self.collections:
                collections_to_search = {category: self.collections[category]}
            else:
                collections_to_search = self.collections
            
            all_results = []
            
            # Search each collection
            for coll_name, collection in collections_to_search.items():
                try:
                    results = collection.query(
                        query_embeddings=[query_embedding],
                        n_results=n_results,
                        where=metadata_filter
                    )
                    
                    # Format results
                    if results['documents'] and results['documents'][0]:
                        for i, doc in enumerate(results['documents'][0]):
                            distance = results['distances'][0][i] if 'distances' in results else 0
                            
                            # Filter by distance threshold
                            if distance <= distance_threshold:
                                result = {
                                    'document': doc,
                                    'metadata': results['metadatas'][0][i],
                                    'distance': distance,
                                    'collection': coll_name
                                }
                                all_results.append(result)
                            else:
                                logger.debug(f"Filtered out result with distance {distance} > {distance_threshold}")
                            
                except Exception as e:
                    logger.error(f"Error searching collection {coll_name}: {e}")
                    continue
            
            # Sort by distance (similarity)
            if all_results and all_results[0].get('distance') is not None:
                all_results.sort(key=lambda x: x.get('distance', float('inf')))
            
            # Return top n_results
            logger.info(f"Found {len(all_results[:n_results])} results for query")
            return all_results[:n_results]
            
        except Exception as e:
            logger.error(f"Error during search: {e}")
            return []
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get database statistics
        
        Returns:
            Statistics dictionary
        """
        stats = {
            'collections': {},
            'total_documents': 0
        }
        
        for name, collection in self.collections.items():
            try:
                count = collection.count()
                stats['collections'][name] = count
                stats['total_documents'] += count
            except Exception as e:
                logger.error(f"Error getting stats for {name}: {e}")
                stats['collections'][name] = 0
        
        return stats
    
    def reset(self):
        """Reset all collections (use with caution!)"""
        logger.warning("Resetting all collections")
        self.client.reset()
        self._initialized = False
        self.__init__()


# Global singleton instance
def get_vector_db_service() -> VectorDBService:
    """Get vector database service instance"""
    return VectorDBService()
