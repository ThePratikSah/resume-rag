import requests
from bs4 import BeautifulSoup
from langchain_core.documents import Document

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

from langchain_openai import OpenAIEmbeddings, ChatOpenAI

embeddings = OpenAIEmbeddings(
    model="nomic-embed-text", check_embedding_ctx_length=False, tiktoken_enabled=False
)
llm = ChatOpenAI(model="deepseek-r1:1.5b", temperature=0)

PERSIST_PATH = "./qdrant_db"
COLLECTION_NAME = "pratik-sah-knowledge"

URLS = ["https://pratik.dev/"]


def load_page(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")

        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        text = soup.get_text(separator="\n", strip=True)
        text = "\n".join(line for line in text.splitlines() if line.strip())

        return Document(page_content=text, metadata={"source": url})
    except Exception as e:
        print(f"  Failed to load {url}: {e}")
        return None


def main():
    client = QdrantClient(path=PERSIST_PATH)

    try:
        client.get_collection(collection_name=COLLECTION_NAME)
        print(f"Found existing collection '{COLLECTION_NAME}', loading it.")
        vectorstore = QdrantVectorStore(
            collection_name=COLLECTION_NAME,
            embeddings=embeddings,
            client=client,
        )
    except Exception:
        client.close()
        print(f"Collection '{COLLECTION_NAME}' not found. Loading data...")

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=150,
            add_start_index=True,
            separators=["\n\n", "\n", " ", ""],
        )

        all_chunks = []

        for url in URLS:
            doc = load_page(url)
            if doc is None:
                continue
            chunks = splitter.split_documents([doc])
            all_chunks.extend(chunks)
            print(f"  Loaded {url} -> {len(chunks)} chunks")

        if not all_chunks:
            print("No content loaded. Exiting.")
            return

        vectorstore = QdrantVectorStore.from_documents(
            all_chunks,
            embedding=embeddings,
            path=PERSIST_PATH,
            collection_name=COLLECTION_NAME,
        )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 10})

    template = """You are a personal assistant for Pratik Sah. Answer questions about Pratik, his work, experience, projects, and blog using only the context below. If the answer is not in the context, say "There is no information about your query."

Context:
{context}

Question:
{question}

Answer:"""

    prompt = ChatPromptTemplate.from_template(template)

    def log_retrieved_docs(docs):
        print(f"\n--- Retrieved {len(docs)} documents ---")
        for i, doc in enumerate(docs):
            print(f"  [{i + 1}] source: {doc.metadata.get('source', 'N/A')}")
            print(f"      preview: {doc.page_content[:200]}...")
        print("--- End of retrieved docs ---\n")
        return docs

    rag_chain = (
        {
            "context": retriever | RunnableLambda(log_retrieved_docs),
            "question": RunnablePassthrough(),
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    print("\n--- Pratik Sah Assistant is ready ---")
    while True:
        query = input("\nYou: ")
        if query.lower() in ["exit", "quit"]:
            break

        response = rag_chain.invoke(query)
        print(f"\nPratik Sah Assistant: {response}")


if __name__ == "__main__":
    main()
