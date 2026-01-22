"""RAG (Retrieval-Augmented Generation) service."""
import numpy as np
import redis
from typing import List, Tuple
import json
import logging
import os

from sentence_transformers import SentenceTransformer
from app.config import settings

logger = logging.getLogger(__name__)


class RAGService:
    """Service untuk Retrieval-Augmented Generation."""

    def __init__(self):
        """Initialize RAG service dengan embedding model dan Redis."""
        try:
            # Initialize Redis connection first
            self.redis_client = redis.from_url(settings.REDIS_URL)
            logger.info("Connected to Redis")
            
            # Model will be loaded lazily when first needed
            self._embedding_model = None
            self.model_cache_dir = os.getenv('TRANSFORMERS_CACHE', '/app/models')
            
        except Exception as e:
            logger.error(f"Error initializing RAG service: {str(e)}")
            raise
    
    @property
    def embedding_model(self):
        """Lazy load embedding model."""
        if self._embedding_model is None:
            try:
                logger.info(f"Loading embedding model: {settings.MODEL_NAME}")
                self._embedding_model = SentenceTransformer(
                    settings.MODEL_NAME,
                    cache_folder=self.model_cache_dir
                )
                logger.info(f"Loaded embedding model from cache: {settings.MODEL_NAME}")
            except Exception as e:
                logger.error(f"Error loading embedding model: {str(e)}")
                raise
        return self._embedding_model

    def encode_text(self, text: str) -> np.ndarray:
        """Encode text to embedding vector."""
        try:
            embedding = self.embedding_model.encode(text, convert_to_numpy=True)
            return embedding
        except Exception as e:
            logger.error(f"Error encoding text: {str(e)}")
            raise

    def store_embedding(self, doc_id: int, chunk_index: int, chunk_text: str, embedding: np.ndarray) -> None:
        """Store embedding di Redis."""
        try:
            key = f"embedding:{doc_id}:{chunk_index}"
            
            # Store embedding dan text
            data = {
                "text": chunk_text,
                "embedding": embedding.tobytes().hex(),  # Convert to hex for storage
                "doc_id": doc_id,
                "chunk_index": chunk_index,
            }
            
            self.redis_client.set(key, json.dumps(data))
            logger.info(f"Stored embedding: {key}")
        except Exception as e:
            logger.error(f"Error storing embedding: {str(e)}")
            raise

    def retrieve_similar(self, query: str, doc_id: int = None, top_k: int = 3) -> List[Tuple[str, float]]:
        """Retrieve similar chunks from document(s). If doc_id is None, search all documents."""
        try:
            # Encode query
            query_embedding = self.encode_text(query)
            
            # Get embeddings - either for specific doc or all docs
            if doc_id is None:
                # Search all documents and text entries
                pattern = "embedding:*"
            else:
                # Search specific document
                pattern = f"embedding:{doc_id}:*"
            
            keys = self.redis_client.keys(pattern)
            
            results = []
            
            for key in keys:
                data = json.loads(self.redis_client.get(key))
                stored_embedding = np.frombuffer(bytes.fromhex(data["embedding"]), dtype=np.float32)
                
                # Calculate similarity
                similarity = self._cosine_similarity(query_embedding, stored_embedding)
                results.append((data["text"], similarity))
            
            # Sort by similarity and return top_k
            results.sort(key=lambda x: x[1], reverse=True)
            return results[:top_k]
        except Exception as e:
            logger.error(f"Error retrieving similar: {str(e)}")
            raise

    def retrieve_from_all_documents(self, query: str, doc_ids: List[int], top_k: int = 5) -> List[Tuple[str, float]]:
        """Retrieve similar chunks dari multiple documents."""
        try:
            all_results = []
            
            for doc_id in doc_ids:
                results = self.retrieve_similar(query, doc_id, top_k)
                all_results.extend(results)
            
            # Sort dan return top_k overall
            all_results.sort(key=lambda x: x[1], reverse=True)
            return all_results[:top_k]
        except Exception as e:
            logger.error(f"Error retrieving from all documents: {str(e)}")
            raise

    def _cosine_similarity(self, vec1: np.ndarray, vec2: np.ndarray) -> float:
        """Calculate cosine similarity between two vectors."""
        dot_product = np.dot(vec1, vec2)
        norm_vec1 = np.linalg.norm(vec1)
        norm_vec2 = np.linalg.norm(vec2)
        
        if norm_vec1 == 0 or norm_vec2 == 0:
            return 0.0
        
        return dot_product / (norm_vec1 * norm_vec2)

    def clear_embeddings(self, doc_id: int) -> None:
        """Clear all embeddings untuk document."""
        try:
            pattern = f"embedding:{doc_id}:*"
            keys = self.redis_client.keys(pattern)
            
            if keys:
                self.redis_client.delete(*keys)
                logger.info(f"Cleared embeddings for document: {doc_id}")
        except Exception as e:
            logger.error(f"Error clearing embeddings: {str(e)}")
            raise


# Create service instance
rag_service = RAGService()
