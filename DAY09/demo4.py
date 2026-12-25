# Web based loader
from langchain_community.document_loaders import WebBaseLoader

URL = "https://api.sunbeaminfo.in/api/v1/courses?page=1&limit=9&domain=sunbeaminfo.in"
loader = WebBaseLoader(URL)
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)