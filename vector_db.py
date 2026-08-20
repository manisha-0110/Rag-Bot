import chromadb
from sentence_transformers import SentenceTransformer


print("Loading embedding model...")

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("Embedding model loaded!")


# Create ChromaDB
chroma_client = chromadb.PersistentClient(
    path="./vectorstore"
)

collection = chroma_client.get_or_create_collection(
    name="education"
)


# Read chunks
with open(
    "data/processed/chunks.txt",
    "r",
    encoding="utf-8"
) as file:
    text = file.read()


# Extract chunks
raw_chunks = text.split("--- CHUNK ")

chunks = []

for chunk in raw_chunks:
    if chunk.strip():
        chunks.append(chunk.strip())


print(f"Total chunks found: {len(chunks)}")


# Create embeddings
embeddings = embedding_model.encode(chunks)


# Store embeddings
for i, chunk in enumerate(chunks):

    collection.add(
        ids=[f"chunk_{i}"],
        documents=[chunk],
        embeddings=[embeddings[i].tolist()]
    )


print("Embeddings created successfully!")
print(f"Total chunks stored: {len(chunks)}")
print("Vector database created successfully!")