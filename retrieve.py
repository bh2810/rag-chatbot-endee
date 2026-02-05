"""
retrieve.py - Retrieval module for Endee RAG Chatbot

This module handles the retrieval of relevant documents from the Endee vector database
and provides utilities for semantic search.
"""

from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any, Optional


class EndeeRetriever:
    """
    Retriever class for querying Endee vector database
    """
    
    def __init__(self, 
                 collection_name: str = "study_notes",
                 model_name: str = "all-MiniLM-L6-v2",
                 top_k: int = 3):
        """
        Initialize the retriever
        
        Args:
            collection_name: Name of Endee collection
            model_name: Sentence Transformer model to use
            top_k: Number of results to return
        """
        self.model = SentenceTransformer(model_name)
        self.collection_name = collection_name
        self.top_k = top_k
        self.model_name = model_name
        
    def encode_query(self, query: str) -> List[float]:
        """
        Convert text query to embedding vector
        
        Args:
            query: Input text query
            
        Returns:
            Embedding vector as list
        """
        return self.model.encode(query).tolist()
    
    def retrieve(self, 
                 client, 
                 query: str, 
                 top_k: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Retrieve relevant documents from Endee for a given query
        
        Args:
            client: Endee client instance
            query: User query text
            top_k: Override default top_k value
            
        Returns:
            List of retrieved documents with metadata
        """
        if top_k is None:
            top_k = self.top_k
            
        # Get collection
        collection = client.get_collection(self.collection_name)
        
        # Encode query
        query_embedding = self.encode_query(query)
        
        # Search in Endee
        results = collection.search(
            vector=query_embedding,
            top_k=top_k
        )
        
        return results
    
    def retrieve_with_scores(self, 
                             client,
                             query: str, 
                             top_k: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        Retrieve documents with relevance scores
        
        Args:
            client: Endee client instance
            query: User query text
            top_k: Override default top_k value
            
        Returns:
            List of documents with scores
        """
        results = self.retrieve(client, query, top_k)
        
        # Add scores if not present
        for i, result in enumerate(results):
            if 'score' not in result:
                result['score'] = 1.0 - (i / len(results))
                
        return results


def format_results(results: List[Dict[str, Any]]) -> str:
    """
    Format retrieval results for display
    
    Args:
        results: List of retrieved documents
        
    Returns:
        Formatted string for display
    """
    if not results:
        return "No relevant documents found."
    
    output = "\n📚 Top relevant notes found:\n"
    
    for i, result in enumerate(results, 1):
        text = result.get('metadata', {}).get('text', 'No text available')
        score = result.get('score', 'N/A')
        
        output += f"\n[Result {i}] (Score: {score})\n"
        output += f"{text}\n"
        output += "-" * 70 + "\n"
    
    return output
