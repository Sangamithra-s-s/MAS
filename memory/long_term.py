import chromadb

class LongTermMemory:
    def __init__(self, collection_name="mas_memory", persist_directory="./chroma_db"):
        try:
            self.client = chromadb.PersistentClient(path=persist_directory)
            self.collection = self.client.get_or_create_collection(name=collection_name)
        except Exception as e:
            print(f"Warning: Failed to initialize ChromaDB. Fallback to Ephemeral. ({e})")
            self.client = chromadb.EphemeralClient()
            self.collection = self.client.get_or_create_collection(name=collection_name)
            
    def store_document(self, id, document, metadata=None):
        self.collection.add(
            documents=[document],
            metadatas=[metadata or {}],
            ids=[str(id)]
        )
        
    def retrieve(self, query, n_results=2):
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results["documents"]
