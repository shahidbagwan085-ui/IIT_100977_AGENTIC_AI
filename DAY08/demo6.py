# load all resume pdfs in given folder
from pathlib import Path
from langchain_docling.loader import DoclingLoader
from langchain_docling.loader import ExportType
 
folder_path = r"D:\IIT_100977_AGENTIC_AI\DAY08\fake-resumes"
folder = Path(folder_path)
pdf_paths = [str(path) for path in folder.glob("*.pdf")]

loader = DoclingLoader(pdf_paths, export_type=ExportType.MARKDOWN)
docs = loader.load()
print("number of docs:", len(docs), "\n\n")

resume_texts = [doc.page_content for doc in docs]
resume_infos = [doc.metadata for doc in docs]
resume_ids = [Path(path).name for path in pdf_paths]

for id in resume_ids:
    print("id:", id)
print("-" * 40)
for info in resume_infos:
    print("info:", info, "\n")
print("-" * 40)
for text in resume_texts:
    print("text:", text, "\n\n")