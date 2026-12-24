import numpy as np
from langchain_openai import OpenAIEmbeddings

emb_model = OpenAIEmbeddings(
    base_url="http://localhost:11434/v1", 
    api_key="dummy-key",
    model="nomic-embed-text:v1.5",
    check_embedding_ctx_length=False
)
sentences = [
    "I love football",
    "Soccer is my favorite sport",
    "Messi talks spanish"
]
vectors = emb_model.embed_documents(sentences)
for i in range(len(sentences)):
    print(f"{sentences[i]} -> Dims:{len(vectors[i])} -> {vectors[i][:4]}...")

def cosine_similarity(a, b):
    # Formula: (A · B) / (||A|| * ||B||)
    cos_sim = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    return cos_sim

print(f"{sentences[0]} <=> {sentences[1]} :: {cosine_similarity(vectors[0], vectors[1])}")
print(f"{sentences[1]} <=> {sentences[2]} :: {cosine_similarity(vectors[1], vectors[2])}")
print(f"{sentences[0]} <=> {sentences[2]} :: {cosine_similarity(vectors[0], vectors[2])}")