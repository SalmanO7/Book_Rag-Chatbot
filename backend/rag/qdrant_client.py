from qdrant_client import QdrantClient
from qdrant_client.http import models
from typing import List, Dict, Any
import uuid
from backend.config import settings

class QdrantManager:
    def __init__(self):
        self.client = QdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key
        )
        self.collection_name = "book_content"
        self._create_collection_if_not_exists()

    def _create_collection_if_not_exists(self):
        """Create the collection if it doesn't exist"""
        try:
            self.client.get_collection(self.collection_name)
        except:
            # Collection doesn't exist, create it
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=models.VectorParams(size=1536, distance=models.Distance.COSINE)  # Assuming OpenAI embeddings
            )

    def add_document(self, content: str, metadata: Dict[str, Any], doc_id: str = None):
        """Add a document to the collection"""
        if doc_id is None:
            doc_id = str(uuid.uuid4())

        # In a real implementation, you would generate embeddings for the content
        # For now, using a placeholder vector
        vector = [0.0] * 1536  # Placeholder - would be actual embedding

        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                models.PointStruct(
                    id=doc_id,
                    vector=vector,
                    payload={
                        "content": content,
                        "metadata": metadata
                    }
                )
            ]
        )
        return doc_id

    def search_documents(self, query_vector: List[float], limit: int = 5) -> List[Dict[str, Any]]:
        """Search for relevant documents based on query vector"""
        results = self.client.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            limit=limit
        )

        return [
            {
                "id": result.id,
                "content": result.payload.get("content", ""),
                "metadata": result.payload.get("metadata", {}),
                "score": result.score
            }
            for result in results
        ]

# Global instance
qdrant_manager = QdrantManager()