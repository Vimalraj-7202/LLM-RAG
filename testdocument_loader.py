from utils.documentLoader import load_documents

def doc_loader():
    file_paths=[
        "C:/projects/LLM/documents/employeeleavepolicy.pdf",
        "C:/projects/LLM/documents/pythoninfo.txt"
    ]

    results=load_documents(file_paths)
    for result in results:
        print("\nFile:", result["metadata"]["source"])
        print(result["content"])
        print(result["metadata"])
doc_loader()