# DirectoryLoader + TextLoader demo
from langchain_community.document_loaders import DirectoryLoader, TextLoader

dirpath = r"D:\IIT_100977_AGENTIC_AI\DAY09"
loader = DirectoryLoader(
    dirpath,
    glob="resume001.txt",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"}
)
docs = loader.load()

print("Number of documents:", len(docs))
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)