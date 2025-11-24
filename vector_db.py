"""Vector database setup and management using Chroma."""
import chromadb
import os

# Initialize Chroma client (creates local database in ./chroma_data)
chroma_client = chromadb.PersistentClient(path="./chroma_data")

# Create or get a collection
collection = chroma_client.get_or_create_collection(
    name="documents",
    metadata={"hnsw:space": "cosine"}
)


def add_documents(documents: list, ids: list, metadatas: list = None):
    """
    Add documents to the vector database.
    
    Args:
        documents: List of text documents
        ids: List of unique IDs for documents
        metadatas: Optional list of metadata dictionaries
    
    Returns:
        Result from Chroma
    """
    if metadatas is None:
        metadatas = [{"source": "user"} for _ in documents]
    
    result = collection.add(
        documents=documents,
        ids=ids,
        metadatas=metadatas
    )
    print(f"✅ Added {len(documents)} documents to vector DB")
    return result


def search_documents(query: str, n_results: int = 3):
    """
    Search for similar documents in the vector database.
    
    Args:
        query: Search query text
        n_results: Number of results to return
    
    Returns:
        Search results with documents and distances
    """
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    return results


def get_all_documents():
    """Get all documents from the collection."""
    return collection.get()


def delete_collection():
    """Delete the entire collection."""
    chroma_client.delete_collection(name="documents")
    print("✅ Collection deleted")


def get_collection_stats():
    """Get statistics about the collection."""
    stats = collection.count()
    print(f"📊 Total documents in collection: {stats}")
    return stats


if __name__ == "__main__":
    # Example usage
    sample_docs = [
        "Python is a high-level programming language.",
        "Machine learning is a subset of artificial intelligence.",
        "Vector databases store embeddings for similarity search.",
        "Chroma is an open-source vector database.",
        "Natural language processing helps computers understand text."
    ]
    
    sample_ids = [f"doc_{i}" for i in range(len(sample_docs))]
    
    # Add documents
    add_documents(sample_docs, sample_ids)
    
    # Search
    print("\n🔍 Search Results:")
    search_query = "What is machine learning?"
    results = search_documents(search_query, n_results=2)
    
    for i, doc in enumerate(results['documents'][0]):
        distance = results['distances'][0][i]
        print(f"\n{i+1}. {doc}")
        print(f"   Similarity: {1 - distance:.2%}")
    
    # Get stats
    print("\n")
    get_collection_stats()
