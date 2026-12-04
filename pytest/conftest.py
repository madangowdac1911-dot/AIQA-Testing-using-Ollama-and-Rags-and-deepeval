import os
import pytest
import deepeval
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.models import OllamaModel
from deepeval.test_case import LLMTestCase
from dotenv import load_dotenv,find_dotenv
from deepeval.evaluate import evaluate
from deepeval.config.settings import reset_settings
import deepeval.metrics.utils as _metrics_utils
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from typing import List
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

#Load environment variables
load_dotenv(find_dotenv(), override=True)

# Confident AI free plan caps test runs; only upload results when DEEPEVAL_UPLOAD=1
if os.getenv("DEEPEVAL_UPLOAD") != "1":
    os.environ.pop("CONFIDENT_API_KEY", None)

# Local Ollama judge models are slow; give deepeval enough time per call/metric
os.environ.setdefault("DEEPEVAL_PER_ATTEMPT_TIMEOUT_SECONDS_OVERRIDE", "300")
os.environ.setdefault("DEEPEVAL_PER_TASK_TIMEOUT_SECONDS_OVERRIDE", "900")

#Rebuild the settings which the metrics should use
_metrics_utils.SETTINGS = reset_settings()

def pytest_configure():
    api_key = os.getenv("CONFIDENT_API_KEY")
    if api_key:
        deepeval.login(api_key)


@pytest.fixture(scope="session")
def judge_model():
    return OllamaModel(model="qwen2.5:7b", base_url="http://localhost:11434", temperature=0)

@pytest.fixture(scope="session")
def llm_app():
    from langchain_ollama import ChatOllama

    llm = ChatOllama(
        base_url="http://localhost:11434",
        model="qwen2.5:7b",
        temperature=0.5,
        num_predict=250
    )

    def _ask(message: str):
        return llm.invoke(message).content

    return _ask

class NomicEmbeddings(OllamaEmbeddings):
    # nomic-embed-text expects task prefixes for good retrieval quality
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return super().embed_documents([f"search_document: {t}" for t in texts])

    def embed_query(self, text: str) -> List[float]:
        return super().embed_query(f"search_query: {text}")

@pytest.fixture(scope="session")
def rag_app():

    # 1. Load the web page
    docs = WebBaseLoader([
        "https://modelcontextprotocol.io/docs/getting-started/intro.md",
        "https://modelcontextprotocol.io/docs/learn/architecture.md",
    ]).load()

    # 2. Split into chunks
    chunks = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)

    # 3. Embed into Chroma using Ollama embeddings
    embeddings = NomicEmbeddings(model="nomic-embed-text", base_url="http://localhost:11434")
    vectorstore = Chroma.from_documents(chunks, embedding=embeddings, collection_name="mcp_web_docs")

    # 4. Retriever + local LLM
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    llm = ChatOllama(model="qwen2.5:7b", base_url="http://localhost:11434", temperature=0)

    def format_docs(docs: List[Document]) -> str:
        return "\n\n".join(doc.page_content for doc in docs)

    template = """Answer the question based only on the following context:
    {context}

    Question: {question}
    """

    prompt = ChatPromptTemplate.from_template(template)

    def retrieve_and_answer(question):
        docs = retriever.invoke(question)
        return format_docs(docs)

    chain = {"context": retriever | format_docs, "question": RunnablePassthrough()} | prompt | llm | StrOutputParser()

    def _ask(message: str):
        return chain.invoke(message)

    return _ask