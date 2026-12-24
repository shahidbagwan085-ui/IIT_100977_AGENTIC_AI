# load all resume pdfs + convert to embedding vector + store in chromadb
import os
from pathlib import Path
from langchain_docling.loader import DoclingLoader
from langchain_docling.loader import ExportType
from langchain.embeddings import init_embeddings
from dotenv import load_dotenv
import chromadb

load_dotenv()

folder_path = r"D:\IIT_100977_AGENTIC_AI\DAY08\fake-resumes"
folder = Path(folder_path)
pdf_paths = [str(path) for path in folder.glob("*.pdf")]

loader = DoclingLoader(pdf_paths, export_type=ExportType.MARKDOWN) 
docs = loader.load()
print("number of docs:", len(docs), "\n\n")

resume_texts = [doc.page_content for doc in docs]
resume_infos = [doc.metadata for doc in docs]
resume_ids = [Path(path).name for path in pdf_paths]

emb_model = init_embeddings(
    model="google_genai:gemini-embedding-2",
    api_key=os.getenv("GEMINI_KEY")
)
emb_vectors = emb_model.embed_documents(resume_texts)

try:
    VECDB_PATH = "./knowledge_base"
    db = chromadb.PersistentClient(VECDB_PATH)
    VECDB_COLLECTION = "resumes"
    collection = db.get_or_create_collection(VECDB_COLLECTION)
    collection.add(ids=resume_ids, embeddings=emb_vectors, metadatas=resume_infos, documents=resume_texts)
    print(f"Resume Emb Vectors Saved in Database: {len(docs)}")
except Exception as err:
    print("ERROR:", err)