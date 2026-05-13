from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

load_dotenv()

openai_client = OpenAI()

# vector embeddings
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large",
)

vector_db = QdrantVectorStore.from_existing_collection(
    url="http://localhost:6333",
    collection_name="learning-rag",
    embedding=embedding_model
)


def process_query(query: str):
    print("searching for:", query)

    search_results = vector_db.similarity_search(query=query)

    context = "\n\n\n".join([
        f"page_content: {doc.page_content}\n"
        f"page_number: {doc.metadata.get('page_label')}\n"
        f"file location: {doc.metadata.get('source')}"
        for doc in search_results
    ])

    SYSTEM_PROMPT = f"""You are a helpful assistant that helps people find information from their documents.
Who answer the question based on the context available content retrieved from the pdf file with page_content and page number.

You should only provide answers that are contained within the context.
Navigate the user to open the right page number in the pdf file.

Context:
{context}
"""

    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ]
    )

    print("response:", response.choices[0].message.content)
    return response.choices[0].message.content
