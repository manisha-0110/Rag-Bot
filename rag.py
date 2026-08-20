import os

import chromadb
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai


# ==========================================
# 1. Load environment variables
# ==========================================

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")


# ==========================================
# 2. Connect to Gemini
# ==========================================

gemini_client = genai.Client(
    api_key=GEMINI_API_KEY
)


# ==========================================
# 3. Load embedding model
# ==========================================

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# ==========================================
# 4. Connect to ChromaDB
# ==========================================

chroma_client = chromadb.PersistentClient(
    path="./vectorstore"
)

collection = chroma_client.get_collection(
    name="education"
)


# ==========================================
# 5. RAG function
# ==========================================

def answer_question(question):

    # Convert question to embedding
    question_embedding = embedding_model.encode(
        question
    ).tolist()


    # Search vector database
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3
    )


    # Retrieved documents
    documents = results["documents"][0]


    # Show retrieved context for debugging
    print("\n===== RETRIEVED CONTEXT =====")

    for i, doc in enumerate(documents):

        print(f"\n--- CHUNK {i + 1} ---")
        print(doc[:500])

    print("\n=============================\n")


    # Combine retrieved chunks
    context = "\n\n".join(documents)


    # ==========================================
    # 6. Grounded prompt
    # ==========================================

    prompt = f"""
You are EduRAG, an educational AI assistant.

Answer the user's question ONLY using the
provided context.

RULES:

1. Do not use outside knowledge.
2. Do not invent facts.
3. Use only information present in the context.
4. Give a clear and educational answer.
5. If the context does not contain enough
   information, say:

"I don't have enough reliable information
in my knowledge base to answer this accurately."

CONTEXT:

{context}

USER QUESTION:

{question}
"""


    # ==========================================
    # 7. Generate answer with Gemini
    # ==========================================

    response = gemini_client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )


    return response.text


# ==========================================
# 8. Terminal testing
# ==========================================

if __name__ == "__main__":

    question = input(
        "Ask an educational question: "
    )

    answer = answer_question(question)

    print("\nEduRAG:")
    print(answer)