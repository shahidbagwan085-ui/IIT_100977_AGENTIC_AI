# load a single resume pdf
from langchain_docling.loader import DoclingLoader
from langchain_docling.loader import ExportType
 
pdf_path = r"D:\IIT_100977_AGENTIC_AI\DAY08\fake-resumes\resume-010.pdf"
loader = DoclingLoader(pdf_path, export_type=ExportType.MARKDOWN) 
docs = loader.load()
print("number of docs:", len(docs))

for doc in docs:
    print(doc, "\n\n")