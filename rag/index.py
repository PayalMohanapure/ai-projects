from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv

load_dotenv()

pdf_filename = input("Enter PDF filename to index (e.g. document.pdf): ").strip()
pdf_path = Path(__file__).parent / pdf_filename

if not pdf_path.exists():
    raise FileNotFoundError(f"PDF not found: {pdf_path}")

loader = PyPDFLoader(file_path=pdf_path)
docs = loader.load()

print(f"Loaded {len(docs)} pages from {pdf_filename}")

# chunk_overlap carries context from the previous chunk so answers aren't cut off at boundaries
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=400
)
chunks = text_splitter.split_documents(documents=docs)

embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large",
)

vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning-rag"
)

print("Indexing of documents done.")
