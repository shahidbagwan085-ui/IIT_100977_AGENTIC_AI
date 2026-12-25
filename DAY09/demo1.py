# TextLoader demo
from langchain_community.document_loaders import TextLoader
filepath = r"D:\IIT_100977_AGENTIC_AI\DAY09\resume001.txt"
loader = TextLoader(filepath)
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)