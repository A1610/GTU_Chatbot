"""
Embedding service using SentenceTransformers
"""
from sentence_transformers import SentenceTransformer
from typing import List, Union
import numpy as np
from backend.config import settings
from backend.utils.logger import setup_logger

logger = setup_logger("embedding_service")


class EmbeddingService:
    """Service for generating text embeddings"""
    
    _instance = None
    
    def __new__(cls):
        """Singleton pattern"""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        """Initialize embedding model"""
        if self._initialized:
            return
        
        logger.info(f"Loading embedding model: {settings.embedding_model}")
        
        try:
            self.model = SentenceTransformer(settings.embedding_model)
            self.embedding_dimension = self.model.get_sentence_embedding_dimension()
            logger.info(f"Embedding model loaded successfully. Dimension: {self.embedding_dimension}")
            self._initialized = True
            
        except Exception as e:
            logger.error(f"Failed to load embedding model: {e}")
            raise
    
    def embed_text(self, text: Union[str, List[str]]) -> Union[List[float], List[List[float]]]:
        """
        Generate embeddings for text
        
        Args:
            text: Single text string or list of strings
            
        Returns:
            Single embedding or list of embeddings
        """
        try:
            if isinstance(text, str):
                embedding = self.model.encode(text, convert_to_numpy=True)
                return embedding.tolist()
            else:
                # Batch encoding for efficiency
                embeddings = self.model.encode(
                    text,
                    convert_to_numpy=True,
                    show_progress_bar=len(text) > 10
                )
                return embeddings.tolist()
                
        except Exception as e:
            logger.error(f"Error generating embeddings: {e}")
            raise
    
    def embed_documents(self, documents: List[str], batch_size: int = 32) -> List[List[float]]:
        """
        Generate embeddings for multiple documents with batching
        
        Args:
            documents: List of text documents
            batch_size: Number of documents to process at once
            
        Returns:
            List of embeddings
        """
        logger.info(f"Generating embeddings for {len(documents)} documents")
        
        try:
            all_embeddings = []
            
            for i in range(0, len(documents), batch_size):
                batch = documents[i:i + batch_size]
                batch_embeddings = self.model.encode(
                    batch,
                    convert_to_numpy=True,
                    show_progress_bar=True
                )
                all_embeddings.extend(batch_embeddings.tolist())
            
            logger.info(f"Generated {len(all_embeddings)} embeddings")
            return all_embeddings
            
        except Exception as e:
            logger.error(f"Error generating batch embeddings: {e}")
            raise
    
    def similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """
        Calculate cosine similarity between two embeddings
        
        Args:
            embedding1: First embedding
            embedding2: Second embedding
            
        Returns:
            Similarity score (0-1)
        """
        vec1 = np.array(embedding1)
        vec2 = np.array(embedding2)
        
        return float(np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2)))


# Global singleton instance
def get_embedding_service() -> EmbeddingService:
    """Get embedding service instance"""
    return EmbeddingService()
