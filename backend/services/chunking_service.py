"""
Text chunking service for splitting documents into semantic chunks
"""
from typing import List, Dict, Any
from backend.utils.logger import setup_logger

logger = setup_logger("chunking_service")


class ChunkingService:
    """Service for splitting text into semantic chunks"""
    
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        """
        Initialize chunking service
        
        Args:
            chunk_size: Maximum characters per chunk
            chunk_overlap: Characters to overlap between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def chunk_text(
        self,
        text: str,
        metadata: Dict[str, Any] = None
    ) -> List[Dict[str, Any]]:
        """
        Split text into chunks with metadata
        
        Args:
            text: Text to chunk
            metadata: Metadata to attach to each chunk
            
        Returns:
            List of chunks with metadata
        """
        if not text:
            return []
        
        chunks = []
        start = 0
        text_length = len(text)
        chunk_index = 0
        
        while start < text_length:
            # Calculate end position
            end = start + self.chunk_size
            
            # If this isn't the last chunk, try to break at a sentence boundary
            if end < text_length:
                # Look for sentence endings near the end position
                sentence_ends = ['. ', '.\n', '! ', '!\n', '? ', '?\n']
                
                # Search backward from end position for sentence boundary
                search_start = max(start, end - 100)
                best_break = end
                
                for i in range(end, search_start, -1):
                    for ending in sentence_ends:
                        if text[i:i+len(ending)] == ending:
                            best_break = i + len(ending)
                            break
                    
                    if best_break != end:
                        break
                
                end = best_break
            
            # Extract chunk
            chunk_text = text[start:end].strip()
            
            if chunk_text:
                chunk = {
                    'text': chunk_text,
                    'metadata': {
                        **(metadata or {}),
                        'chunk_index': chunk_index,
                        'start_char': start,
                        'end_char': end
                    }
                }
                chunks.append(chunk)
                chunk_index += 1
            
            # Move start position with overlap
            start = end - self.chunk_overlap
        
        logger.debug(f"Split text into {len(chunks)} chunks")
        return chunks
    
    def chunk_documents(
        self,
        documents: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Chunk multiple documents
        
        Args:
            documents: List of documents with 'content' and optional 'metadata'
            
        Returns:
            List of chunks from all documents
        """
        all_chunks = []
        
        for doc_index, doc in enumerate(documents):
            content = doc.get('content', '')
            
            # Build metadata for chunks
            chunk_metadata = {
                'document_index': doc_index,
                'title': doc.get('title', ''),
                'url': doc.get('url', ''),
                'category': doc.get('category', ''),
                'date': doc.get('date', ''),
                **doc.get('metadata', {})
            }
            
            # Chunk thedocument
            doc_chunks = self.chunk_text(content, chunk_metadata)
            all_chunks.extend(doc_chunks)
        
        logger.info(f"Chunked {len(documents)} documents into {len(all_chunks)} chunks")
        return all_chunks
