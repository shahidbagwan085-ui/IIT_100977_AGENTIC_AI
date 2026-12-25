# CSVLoader demo
from langchain_community.document_loaders import CSVLoader
filepath = r"D:\IIT_100977_AGENTIC_AI\DAY09\emp_hdr.csv"
loader = CSVLoader(filepath, source_column="empno")
docs = loader.load()
for doc in docs:
    print(doc.metadata, "\n")
    print(doc.page_content)
    print("=" * 60)