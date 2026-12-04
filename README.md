# AIQADEMO – Testing AI Applications with Python, Pytest, DeepEval, RAGAS, Hugging Face & Ollama

A guide to testing AI/LLM applications, written for beginners. It starts with **Python basics**, moves on to **pytest**
(fixtures, markers, parametrize, conftest, hooks) and then covers **LLM testing**: **Ollama** (local LLMs),
**Hugging Face**, **RAG**, **DeepEval** and **RAGAS**.

---

## Table of Contents

1. [Project Structure](#1-project-structure)
2. [Setup & Installation](#2-setup--installation)
3. [Python Basics (Starting from Zero)](#3-python-basics-starting-from-zero)
4. [Pytest from Scratch](#4-pytest-from-scratch)
   - 4.1 First test · 4.2 Running tests · 4.3 Assertions · 4.4 Test classes
   - 4.5 Fixtures · 4.6 Fixture scopes · 4.7 conftest.py · 4.8 Parametrize
   - 4.9 Markers · 4.10 pytest.ini · 4.11 Hooks · 4.12 Useful plugins
5. [LLM Fundamentals](#5-llm-fundamentals)
6. [Ollama – Running LLMs Locally](#6-ollama--running-llms-locally)
7. [Hugging Face – Transformers & Evaluate](#7-hugging-face--transformers--evaluate)
8. [RAG – Retrieval Augmented Generation](#8-rag--retrieval-augmented-generation)
9. [DeepEval – Testing LLMs, RAG and Agents](#9-deepeval--testing-llms-rag-and-agents)
10. [RAGAS – RAG Assessment](#10-ragas--rag-assessment)
11. [DeepEval vs RAGAS vs HF Evaluate](#11-deepeval-vs-ragas-vs-hf-evaluate)
12. [Cheat Sheet](#12-cheat-sheet)
13. [Troubleshooting](#13-troubleshooting)

---

## 1. Project Structure

```
AIQADEMO(Madan)/
├── conftest.py                     # Loads .env (CONFIDENT_API_KEY etc.) for every test
├── pytest.ini                      # Registers custom markers (smoke, regression, slow)
├── requirements.txt                # Python dependencies
├── .env                            # Secrets (NOT committed)
│
├── pytest/                         # Pytest intro examples
│   ├── test_firsttest.py
│   ├── test_withClasses.py
│   ├── test_withConfTest.py
│   └── conftest.py
│
├── pytestlearning/                 # Pytest deep-dive
│   ├── pytest.ini                  # testpaths / addopts (this is the active config when running here)
│   ├── test_first.py / test_second.py / test_third.py
│   ├── fixture/                    # Fixtures, scopes, yield teardown, shared fixtures
│   ├── fixtures_playwright/        # Fixture chaining (browser -> page)
│   ├── Parameterize/               # @pytest.mark.parametrize (calc.py + tests)
│   └── Markers/                    # skip, skipif, xfail, custom markers
│
├── Section1_Introduction/                      # Installation & first DeepEval + Ollama setup
├── Section2_UsingLocalLLMForActualDataCreation/ # Generate test data with a local LLM
├── Section3_TestingRAGApplication/             # Build a RAG + test with DeepEval
├── Section4_TestingRAGAdvanced/                # Advanced RAG metrics
├── Section5_AIAgentTesting/                    # Tool-calling agents + ToolCorrectnessMetric
├── Section6_TestingWithRagas/                  # RAGAS basics
├── Section7_TestingRAGWithRAGAs/               # RAGAS on a full RAG pipeline
├── Section8_TestingLLms/                       # Ollama + Hugging Face pipelines
├── Section9_TestingLLMsAdvanced/               # HF evaluate: accuracy, F1, precision, recall
├── Section10_ComponentsTestingRAGApplication/  # Component-level tracing (@observe) for RAG
└── Section11_AIAgentComponentsTesting/         # Component-level tracing for agents
```

---

## 2. Setup & Installation

### 2.1 Prerequisites
- **Python 3.11+** (this project uses a venv called `myenv315`)
- **Ollama**: https://ollama.com/download
- **VS Code / Windsurf** with the Python and Jupyter extensions

### 2.2 Create & activate a virtual environment (Windows PowerShell)
```powershell
python -m venv myenv315
.\myenv315\Scripts\Activate.ps1
python -m pip install --upgrade pip
```
macOS/Linux: `source myenv315/bin/activate`

### 2.3 Install dependencies
```powershell
pip install -r requirements.txt

# Extra libraries used by some notebooks
pip install ragas ollama transformers torch evaluate scikit-learn langchain-openai
pip install pytest-xdist pytest-rerunfailures pytest-repeat pytest-asyncio
```

### 2.4 Pull the local models
```powershell
ollama pull qwen2.5:7b          # main chat LLM + "judge" model for evaluation
ollama pull nomic-embed-text    # embedding model used for RAG
ollama pull qwen2.5:3b          # small/fast model (Section 8)
ollama pull deepseek-r1         # reasoning model (Sections 2 & 8)
ollama list                     # verify
```
Ollama serves the models at `http://localhost:11434`.

### 2.5 `.env` file (project root)
```env
CONFIDENT_API_KEY=your_confident_ai_key   # optional – uploads DeepEval results to Confident AI
OPENAI_API_KEY=sk-...                     # optional – only if you use OpenAI instead of Ollama
OLLAMA_URL=http://localhost:11434
```
The root `conftest.py` loads it automatically with `python-dotenv`. **Never commit `.env`.**

---

## 3. Python Basics (Starting from Zero)

You only need this much Python to follow the rest of the guide.

### 3.1 Variables & data types
```python
name = "Madan"          # str
age = 30                # int
score = 9.5             # float
is_active = True        # bool
nothing = None          # NoneType

print(type(name))       # <class 'str'>
print(f"{name} is {age} years old")   # f-string formatting
```

### 3.2 Collections
```python
fruits = ["apple", "banana"]               # list    – ordered, mutable
point = (10, 20)                           # tuple   – ordered, immutable
unique = {1, 2, 3}                         # set     – unique items
user = {"name": "Madan", "role": "QA"}     # dict    – key/value

fruits.append("mango")
print(user["name"], user.get("email", "n/a"))
```

### 3.3 Conditions & loops
```python
if age >= 18:
    print("adult")
elif age > 12:
    print("teen")
else:
    print("child")

for f in fruits:
    print(f)

for i, f in enumerate(fruits):
    print(i, f)

count = 0
while count < 3:
    count += 1

squares = [x * x for x in range(5)]        # list comprehension -> [0, 1, 4, 9, 16]
```

### 3.4 Functions
```python
def add(a: int, b: int = 0) -> int:        # type hints + default value
    return a + b

def log(*args, **kwargs):                  # any number of positional / keyword args
    print(args, kwargs)

square = lambda x: x * x                   # anonymous function
```

### 3.5 Classes (OOP)
```python
class User:
    def __init__(self, name, role="viewer"):
        self.name = name
        self.role = role

    def is_admin(self):
        return self.role == "admin"

class Admin(User):                         # inheritance
    def __init__(self, name):
        super().__init__(name, role="admin")

print(Admin("Madan").is_admin())           # True
```

### 3.6 Modules & imports
```python
import os
from pathlib import Path
from calc import add            # import from your own file calc.py

print(os.getenv("OLLAMA_URL", "http://localhost:11434"))
```

### 3.7 Exceptions
```python
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("error:", e)
finally:
    print("always runs")

raise ValueError("bad input")   # raise your own
```

### 3.8 Files & JSON
```python
import json

with open("data.json", "w") as f:         # 'with' closes the file automatically
    json.dump({"q": "What is RAG?"}, f)

with open("data.json") as f:
    data = json.load(f)
```

### 3.9 Decorators (important: pytest markers and fixtures are decorators)
```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("before")
        result = func(*args, **kwargs)
        print("after")
        return result
    return wrapper

@my_decorator
def greet():
    print("hello")
```

### 3.10 Generators & `yield` (pytest fixtures use this for teardown)
```python
def numbers():
    print("setup")
    yield 1          # pauses here and hands back a value
    print("teardown")  # runs when the generator is resumed

gen = numbers()
next(gen)            # "setup", returns 1
```

### 3.11 async / await (used by DeepEval/RAGAS internally)
```python
import asyncio

async def fetch():
    await asyncio.sleep(1)
    return "done"

print(asyncio.run(fetch()))
```

---

## 4. Pytest from Scratch

### 4.1 Your first test
Pytest collects files named `test_*.py` or `*_test.py`, functions named `test_*`, and classes named `Test*` (with no `__init__`).

```python
# test_first.py
def test_addition():
    assert 1 + 1 == 2
```

### 4.2 Running tests
```powershell
pytest                              # run everything under testpaths / current folder
pytest test_first.py                # one file
pytest test_first.py::test_addition # one test
pytest -v                           # verbose
pytest -vv                          # extra verbose (full diffs)
pytest -s                           # show print() output
pytest -k "add and not divide"      # select tests by name expression
pytest -m smoke                     # select tests by marker
pytest -x                           # stop at first failure
pytest --maxfail=2                  # stop after 2 failures
pytest --lf                         # rerun only last-failed tests
pytest --collect-only               # list tests without running them
pytest --markers                    # list all registered markers
pytest -n 4                         # run in parallel (pytest-xdist)
pytest --reruns 2                   # retry flaky tests (pytest-rerunfailures)
pytest --count 3                    # repeat each test (pytest-repeat)
```

### 4.3 Assertions
```python
import pytest

def test_assertions():
    assert "rag" in "testing rag apps"
    assert [1, 2] == [1, 2]
    assert 0.1 + 0.2 == pytest.approx(0.3)      # float comparison

def test_exception():
    with pytest.raises(ZeroDivisionError):
        1 / 0

def test_exception_message():
    with pytest.raises(ValueError, match="invalid"):
        raise ValueError("invalid input")
```

### 4.4 Grouping tests in classes
```python
class TestCalculator:
    def test_add(self):
        assert 2 + 3 == 5

    def test_subtract(self):
        assert 5 - 3 == 2

    class TestNested:                   # nested classes also work
        def test_multiply(self):
            assert 2 * 3 == 6
```
Run only one class: `pytest test_file.py::TestCalculator`

### 4.5 Fixtures – reusable setup & teardown
A **fixture** provides data or resources to a test. A test asks for a fixture by naming it as a parameter.

```python
import pytest

@pytest.fixture
def user():
    return {"name": "Madan", "role": "admin"}

def test_user_role(user):               # pytest injects the fixture
    assert user["role"] == "admin"
```

**Setup + teardown with `yield`** (see `pytestlearning/fixture/conftest.py`):
```python
@pytest.fixture
def db_connection():
    connection = "connected"            # SETUP
    print("Setting up DB")
    yield connection                    # value handed to the test
    print("Tearing down DB")            # TEARDOWN (runs even if the test fails)
```

**Fixture chaining**: one fixture uses another (see `pytestlearning/fixtures_playwright/conftest.py`):
```python
@pytest.fixture(scope="session")
def browser():
    b = {"name": "chrome"}
    yield b
    print("closing browser")

@pytest.fixture(scope="module")
def page(browser):                      # depends on browser
    yield {"url": "https://www.google.com", "browser": browser["name"]}

def test_login(page):
    assert page["browser"] == "chrome"
```

**Other fixture features**
```python
@pytest.fixture(autouse=True)           # runs for every test automatically
def log_start():
    print("test starting")

@pytest.fixture(params=["chrome", "firefox"])   # parametrized fixture: each test runs twice
def browser_name(request):
    return request.param

@pytest.mark.usefixtures("log_start")   # use a fixture without needing its value
def test_something():
    ...
```

**Built-in fixtures you'll use**: `tmp_path` (temp dir), `monkeypatch` (patch env/attrs), `capsys` (capture stdout), `request` (test info), `caplog` (logs).
```python
def test_env(monkeypatch):
    monkeypatch.setenv("OLLAMA_URL", "http://fake:11434")
    import os
    assert os.getenv("OLLAMA_URL") == "http://fake:11434"
```

### 4.6 Fixture scopes
| Scope      | Created once per…            | Typical use                      |
|------------|------------------------------|----------------------------------|
| `function` | each test (default)          | fresh test data                  |
| `class`    | each test class              | shared object for a class        |
| `module`   | each `.py` file              | page / API client                |
| `package`  | each package (folder)        | package-level resources          |
| `session`  | whole `pytest` run           | browser, DB, LLM client, vector store |

```python
@pytest.fixture(scope="session")
def llm():
    from langchain_ollama import ChatOllama
    return ChatOllama(model="qwen2.5:7b", temperature=0)
```

### 4.7 `conftest.py` – shared fixtures & hooks
- Fixtures placed in `conftest.py` are available to every test in that folder and its subfolders. **No import needed.**
- You can have several conftest files at different levels (root, `pytest/`, `pytestlearning/fixture/`…).
- The root `conftest.py` in this project loads `.env` for all tests.

### 4.8 Parametrize – one test, many data sets
See `pytestlearning/Parameterize/test_calc.py`.

```python
import pytest
from calc import add

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (-5, 3, -2),
    (10, 5, 15),
])
def test_add(a, b, expected):
    assert add(a, b) == expected
```

**With readable IDs and per-case markers**
```python
@pytest.mark.parametrize("a, b, expected", [
    pytest.param(2, 3, 5, id="positive"),
    pytest.param(-5, 3, -2, id="negative"),
    pytest.param(1, 0, 99, id="known_bug", marks=pytest.mark.xfail),
])
def test_add_ids(a, b, expected):
    assert add(a, b) == expected
```

**Stacked parametrize = cartesian product (2 × 2 = 4 tests)**
```python
@pytest.mark.parametrize("browser", ["chrome", "firefox"])
@pytest.mark.parametrize("user", ["admin", "guest"])
def test_login(browser, user):
    ...
```

**Parametrize an LLM test**
```python
@pytest.mark.parametrize("question, keyword", [
    ("What is the capital of France?", "Paris"),
    ("Who wrote Hamlet?", "Shakespeare"),
])
def test_llm_answers(llm, question, keyword):
    assert keyword.lower() in llm.invoke(question).content.lower()
```

### 4.9 Markers – tagging, skipping and expected failures
See `pytestlearning/Markers/test_markers.py`.

**Built-in markers**
```python
import os, sys, pytest

@pytest.mark.skip(reason="Not ready yet")
def test_skip(): ...

@pytest.mark.skipif(sys.platform == "win32", reason="Linux only")
def test_linux_only(): ...

@pytest.mark.skipif(os.getenv("ENV") == "prod", reason="Do not run in prod")
def test_not_in_prod(): ...

@pytest.mark.xfail(reason="Known bug #123")
def test_known_bug():
    assert 1 == 2          # reported as XFAIL, not FAIL

@pytest.mark.xfail(strict=True)   # if it unexpectedly passes -> FAIL
def test_strict(): ...
```

Skip from inside a test: `pytest.skip("reason")`. Skip a whole module if a library is missing: `ragas = pytest.importorskip("ragas")`.

**Custom markers**
```python
@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.slow
def test_admin_user():
    assert True
```

Run by marker expression:
```powershell
pytest -m smoke
pytest -m "smoke and slow"
pytest -m "smoke or regression"
pytest -m "not slow"
```

**Register custom markers** to remove the `PytestUnknownMarkWarning`. Add them to the `pytest.ini` that is actually active. pytest prints this as `configfile:` in the header. When you run from `pytestlearning/`, that file is `pytestlearning/pytest.ini`:
```ini
[pytest]
testpaths = .
addopts = -v
markers =
    smoke: quick sanity tests
    regression: full regression suite
    slow: long running tests
    llm: tests that call a real LLM
```
Add `--strict-markers` to `addopts` to turn unknown markers into errors.

**Result letters**: `.` passed · `F` failed · `E` error · `s` skipped · `x` xfailed · `X` xpassed.

### 4.10 `pytest.ini` – configuration
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v -s --strict-markers
markers =
    smoke: smoke tests
log_cli = true
log_cli_level = INFO
filterwarnings =
    ignore::DeprecationWarning
```
pytest uses the **first** `pytest.ini` / `pyproject.toml` / `tox.ini` it finds by walking up from the paths you pass on the command line. That location becomes `rootdir`.

### 4.11 Hooks – customize pytest itself (in `conftest.py`)
```python
def pytest_sessionstart(session):
    print("Session starting...")

def pytest_sessionfinish(session, exitstatus):
    print("Running teardown with pytest sessionfinish...")

def pytest_runtest_logreport(report):
    if report.skipped:
        print(f"Test {report.nodeid} was skipped. Reason: {report.longrepr}")

def pytest_addoption(parser):                   # custom CLI option
    parser.addoption("--model", default="qwen2.5:7b")

import pytest
@pytest.fixture
def model_name(request):
    return request.config.getoption("--model")  # pytest --model qwen2.5:3b
```

### 4.12 Useful plugins
| Plugin                 | Purpose                                  | Usage                 |
|------------------------|------------------------------------------|-----------------------|
| `pytest-xdist`         | parallel execution                       | `pytest -n auto`      |
| `pytest-rerunfailures` | retry flaky tests (LLMs are flaky!)      | `pytest --reruns 2`   |
| `pytest-repeat`        | repeat tests                             | `pytest --count 5`    |
| `pytest-asyncio`       | async tests                              | `@pytest.mark.asyncio`|
| `pytest-html`          | HTML report                              | `pytest --html=r.html`|
| `pytest-playwright`    | browser UI testing                       | `page` fixture        |

---

## 5. LLM Fundamentals

| Term | Meaning |
|------|---------|
| **LLM** | Large Language Model. It predicts the next token (e.g. Qwen, Llama, GPT, DeepSeek). |
| **Token** | A piece of a word. Models have token limits (the context window). |
| **Prompt** | The input instructions and question sent to the model. |
| **System prompt** | Hidden instructions that set the model's behavior or role. |
| **Temperature** | Randomness. `0` gives the most repeatable output, which is **best for testing**. |
| **Embedding** | A vector (list of numbers) that represents the meaning of text. |
| **Hallucination** | A confident answer that is not grounded in facts or context. |
| **LLM-as-a-Judge** | Using another LLM to score an output (DeepEval and RAGAS work this way). |
| **Agent** | An LLM that decides which **tools** (functions) to call to finish a task. |

**Why LLM testing is different**: outputs vary from run to run and are rarely exact matches, so we use
**semantic metrics and scores between 0 and 1 with thresholds** instead of `==`.

---

## 6. Ollama – Running LLMs Locally

Ollama runs open-source models on your own machine. It is free and private, and it works offline.

```powershell
ollama pull qwen2.5:7b
ollama run qwen2.5:7b "Explain RAG in one line"
ollama list
ollama ps            # models currently loaded
ollama rm <model>
```

**Python – `ollama` library** (Section 8)
```python
import ollama

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": "What is software testing?"}],
)
print(response["message"]["content"])
```

**Python – LangChain** (used across the notebooks)
```python
from langchain_ollama import ChatOllama, OllamaEmbeddings

OLLAMA_URL = "http://localhost:11434"
llm = ChatOllama(model="qwen2.5:7b", base_url=OLLAMA_URL, temperature=0)
embeddings = OllamaEmbeddings(model="nomic-embed-text", base_url=OLLAMA_URL)

print(llm.invoke("Hello!").content)
vector = embeddings.embed_query("hello")   # list of floats
```

**Pytest + Ollama**
```python
import pytest
from langchain_ollama import ChatOllama

@pytest.fixture(scope="session")
def llm():
    return ChatOllama(model="qwen2.5:7b", temperature=0)

@pytest.mark.llm
def test_capital(llm):
    assert "paris" in llm.invoke("Capital of France? One word.").content.lower()
```

---

## 7. Hugging Face – Transformers & Evaluate

**Hugging Face** hosts thousands of models. `transformers.pipeline` downloads a model and runs it in one line.

```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis")
print(classifier("I love testing!"))        # [{'label': 'POSITIVE', 'score': 0.99}]

ner = pipeline("ner", aggregation_strategy="simple", model="dslim/bert-base-NER")
print(ner("Madan works at Microsoft in Bangalore"))

generator = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")
print(generator("Write a test case for login:", max_new_tokens=50))
```

Common pipeline tasks: `sentiment-analysis`, `text-classification`, `ner`, `summarization`,
`translation`, `question-answering`, `text-generation`, `zero-shot-classification`.

**HF `evaluate`: classic ML metrics** (Section 9)
```python
import evaluate

accuracy = evaluate.load("accuracy")
f1 = evaluate.load("f1")
precision = evaluate.load("precision")
recall = evaluate.load("recall")

preds = [1, 0, 1, 1]
refs  = [1, 0, 0, 1]
print(accuracy.compute(predictions=preds, references=refs))   # {'accuracy': 0.75}
print(f1.compute(predictions=preds, references=refs))
```

| Metric | Meaning |
|--------|---------|
| Accuracy  | correct / total |
| Precision | of the items predicted positive, how many really are positive |
| Recall    | of the actual positives, how many were found |
| F1        | harmonic mean of precision and recall |
| Exact match | prediction string == reference string |

**Testing a HF model with pytest + parametrize**
```python
import pytest
from transformers import pipeline

@pytest.fixture(scope="module")
def sentiment():
    return pipeline("sentiment-analysis")

@pytest.mark.parametrize("text, expected", [
    ("I love this product", "POSITIVE"),
    ("This is terrible", "NEGATIVE"),
])
def test_sentiment(sentiment, text, expected):
    assert sentiment(text)[0]["label"] == expected
```

---

## 8. RAG – Retrieval Augmented Generation

**Problem**: an LLM doesn't know your private or recent data.
**Solution**: *retrieve* relevant documents and *add* them to the prompt so the LLM *generates* an answer grounded in them.

```
            ┌───────────── INDEXING (once) ─────────────┐
Documents → Load → Split into chunks → Embed → Vector DB (Chroma)
            └───────────────────────────────────────────┘

            ┌───────────── QUERYING (every question) ───┐
Question → Embed → Retrieve top-k chunks → Prompt(context + question) → LLM → Answer
            └───────────────────────────────────────────┘
```

**Minimal RAG with LangChain + Ollama + Chroma** (Sections 3, 4, 6, 7, 10)
```python
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# 1. Load
docs = WebBaseLoader("https://example.com/article").load()

# 2. Split
chunks = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_documents(docs)

# 3. Embed + store
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = Chroma.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# 4. Prompt + LLM
prompt = ChatPromptTemplate.from_template(
    "Answer ONLY from the context.\n\nContext:\n{context}\n\nQuestion: {question}"
)
llm = ChatOllama(model="qwen2.5:7b", temperature=0)

def format_docs(docs):
    return "\n\n".join(d.page_content for d in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt | llm | StrOutputParser()
)

print(rag_chain.invoke("What is the article about?"))
```

**What can go wrong in RAG, and the metric that catches it**
| Failure | Component | Metric |
|---------|-----------|--------|
| Retrieved irrelevant chunks | Retriever | Contextual Relevancy / Context Precision |
| Missed important chunks | Retriever | Contextual Recall / Context Recall |
| Wrong ranking of chunks | Retriever | Contextual Precision |
| Answer invents facts | Generator | Faithfulness |
| Answer is off-topic | Generator | Answer Relevancy |
| Answer is factually wrong | Generator | Factual Correctness / Correctness (GEval) |

---

## 9. DeepEval – Testing LLMs, RAG and Agents

**DeepEval** works like "pytest for LLMs". You build `LLMTestCase`s, pick metrics, and assert that
the scores pass a threshold. A judge LLM computes the scores, and here that judge is a local Ollama model.

### 9.1 Configure a local judge
```python
from deepeval.models import OllamaModel
judge = OllamaModel(model="qwen2.5:7b", base_url="http://localhost:11434", temperature=0)
```
Or set it globally from the CLI: `deepeval set-ollama qwen2.5:7b`

### 9.2 Core concepts
| Concept | What it is |
|---------|------------|
| `LLMTestCase` | `input`, `actual_output`, `expected_output`, `retrieval_context`, `context`, `tools_called`, `expected_tools` |
| Metric | Scores a test case from 0 to 1 and passes if score ≥ `threshold` |
| `evaluate()` | Runs many test cases × metrics (notebook style) |
| `assert_test()` | Pytest-style assertion |
| `EvaluationDataset` / `Golden` | A reusable set of inputs and expected outputs |
| `@observe` | Traces individual components (retriever, LLM, tool) |
| Confident AI | Optional cloud dashboard (`CONFIDENT_API_KEY`) |

### 9.3 Common metrics
| Metric | Needs | Checks |
|--------|-------|--------|
| `AnswerRelevancyMetric` | input, actual_output | Does the answer address the question? |
| `FaithfulnessMetric` | actual_output, retrieval_context | Is the answer grounded in the context? |
| `ContextualRelevancyMetric` | input, retrieval_context | Is the retrieved context relevant? |
| `ContextualPrecisionMetric` | input, expected_output, retrieval_context | Are the relevant chunks ranked first? |
| `ContextualRecallMetric` | expected_output, retrieval_context | Did retrieval find everything needed? |
| `HallucinationMetric` | actual_output, context | Does the output contradict the context? |
| `GEval` | custom criteria | Any custom rubric (correctness, tone…) |
| `ToolCorrectnessMetric` | tools_called, expected_tools | Did the agent call the right tools? |
| `BiasMetric`, `ToxicityMetric` | actual_output | Safety checks |

### 9.4 Notebook style – `evaluate()`
```python
from deepeval import evaluate
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric

test_case = LLMTestCase(
    input="What is RAG?",
    actual_output=rag_chain.invoke("What is RAG?"),
    retrieval_context=[d.page_content for d in retriever.invoke("What is RAG?")],
)

evaluate(
    test_cases=[test_case],
    metrics=[
        AnswerRelevancyMetric(threshold=0.7, model=judge),
        FaithfulnessMetric(threshold=0.7, model=judge),
    ],
)
```

### 9.5 Pytest style – `assert_test()` + parametrize
```python
# test_rag_deepeval.py
import pytest
from deepeval import assert_test
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric
from deepeval.models import OllamaModel

judge = OllamaModel(model="qwen2.5:7b", temperature=0)

@pytest.mark.parametrize("question", [
    "What is RAG?",
    "Why do we split documents into chunks?",
])
def test_rag(question):
    tc = LLMTestCase(
        input=question,
        actual_output=rag_chain.invoke(question),
        retrieval_context=[d.page_content for d in retriever.invoke(question)],
    )
    assert_test(tc, [
        AnswerRelevancyMetric(threshold=0.7, model=judge),
        FaithfulnessMetric(threshold=0.7, model=judge),
    ])
```
Run it:
```powershell
deepeval test run test_rag_deepeval.py     # pretty report (+ upload to Confident AI if key set)
pytest test_rag_deepeval.py -v             # plain pytest also works
```

### 9.6 GEval – custom criteria
```python
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCaseParams

correctness = GEval(
    name="Correctness",
    criteria="Is the actual output factually correct compared to the expected output?",
    evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT, LLMTestCaseParams.EXPECTED_OUTPUT],
    threshold=0.7,
    model=judge,
)
```

### 9.7 Datasets & Goldens
```python
from deepeval.dataset import EvaluationDataset, Golden

dataset = EvaluationDataset(goldens=[
    Golden(input="What is RAG?", expected_output="Retrieval Augmented Generation ..."),
])

for golden in dataset.goldens:
    ...  # run your app, build LLMTestCase, evaluate
```

### 9.8 Agent testing – tool correctness (Sections 5 & 11)
```python
from deepeval.test_case import LLMTestCase, ToolCall
from deepeval.metrics import ToolCorrectnessMetric

tc = LLMTestCase(
    input="What's the weather in Bangalore?",
    actual_output="It is 25°C in Bangalore.",
    tools_called=[ToolCall(name="get_weather")],
    expected_tools=[ToolCall(name="get_weather")],
)
evaluate([tc], [ToolCorrectnessMetric(model=judge)])
```

### 9.9 Component-level tracing with `@observe` (Sections 10 & 11)
```python
from deepeval.tracing import observe, update_current_span
from deepeval.metrics import ContextualRelevancyMetric
from deepeval.test_case import LLMTestCase

@observe(type="retriever", metrics=[ContextualRelevancyMetric(model=judge)])
def retrieve(query):
    chunks = [d.page_content for d in retriever.invoke(query)]
    update_current_span(test_case=LLMTestCase(input=query, actual_output="", retrieval_context=chunks))
    return chunks

@observe(type="llm", model="qwen2.5:7b")
def generate(query, chunks):
    return llm.invoke(f"Context: {chunks}\nQ: {query}").content
```
Each component (retriever, LLM, tool) is scored **separately**, so you can see exactly which part failed.

---

## 10. RAGAS – RAG Assessment

**RAGAS** is another framework for evaluating RAG pipelines. Like DeepEval it uses LLM-as-a-judge, but
it works on **datasets of samples**.

### 10.1 Setup a local judge
```python
from langchain_ollama import ChatOllama, OllamaEmbeddings
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.run_config import RunConfig

evaluator_llm = LangchainLLMWrapper(ChatOllama(model="qwen2.5:7b", temperature=0))
evaluator_embeddings = LangchainEmbeddingsWrapper(OllamaEmbeddings(model="nomic-embed-text"))
run_config = RunConfig(timeout=300, max_workers=1)   # local models are slow → be generous
```

### 10.2 Build a dataset & evaluate
```python
from ragas import EvaluationDataset, SingleTurnSample, evaluate
from ragas.metrics import LLMContextRecall, Faithfulness, FactualCorrectness, ResponseRelevancy

samples = [
    SingleTurnSample(
        user_input="What is RAG?",
        response=rag_chain.invoke("What is RAG?"),
        retrieved_contexts=[d.page_content for d in retriever.invoke("What is RAG?")],
        reference="RAG retrieves documents and uses them to ground LLM answers.",
    )
]
dataset = EvaluationDataset(samples=samples)

result = evaluate(
    dataset=dataset,
    metrics=[LLMContextRecall(), Faithfulness(), FactualCorrectness(), ResponseRelevancy()],
    llm=evaluator_llm,
    embeddings=evaluator_embeddings,
    run_config=run_config,
)
print(result)
result.to_pandas()
```

### 10.3 RAGAS metrics
| Metric | Checks |
|--------|--------|
| `Faithfulness` | Claims in the response are supported by the retrieved contexts |
| `ResponseRelevancy` / `AnswerRelevancy` | Response is relevant to the question |
| `LLMContextRecall` | Retrieved contexts cover the reference answer |
| `LLMContextPrecisionWithReference` | Relevant contexts are ranked higher |
| `FactualCorrectness` | Response is factually consistent with the reference |
| `NoiseSensitivity` | How often irrelevant context leads to wrong answers |
| `AspectCritic` | Custom yes/no criterion (e.g. "is it harmful?") |

### 10.4 RAGAS inside pytest
```python
import pytest

@pytest.mark.slow
def test_rag_faithfulness():
    result = evaluate(dataset=dataset, metrics=[Faithfulness()],
                      llm=evaluator_llm, run_config=run_config)
    assert result["faithfulness"][0] >= 0.7
```

---

## 11. DeepEval vs RAGAS vs HF Evaluate

| | DeepEval | RAGAS | HF `evaluate` |
|---|---|---|---|
| Style | pytest-like (`assert_test`, `deepeval test run`) | dataset → `evaluate()` → DataFrame | `metric.compute()` |
| Best for | LLM apps, RAG, agents, CI/CD | RAG pipeline evaluation | Classic ML / NLP models |
| Judge | LLM (Ollama/OpenAI) | LLM + embeddings | None (deterministic) |
| Agents / tools | Yes (`ToolCorrectnessMetric`) | Limited | No |
| Component tracing | Yes (`@observe`) | No | No |
| Dashboard | Confident AI | – | – |

---

## 12. Cheat Sheet

```powershell
# Environment
.\myenv315\Scripts\Activate.ps1
pip install -r requirements.txt

# Ollama
ollama serve
ollama pull qwen2.5:7b
ollama list

# Pytest
pytest -v -s                         # verbose + prints
pytest -m "smoke and not slow"       # markers
pytest -k "login"                    # by name
pytest --lf -x                       # last failed, stop at first failure
pytest -n auto --reruns 2            # parallel + retries
pytest --markers                     # list markers

# DeepEval
deepeval set-ollama qwen2.5:7b
deepeval test run test_file.py
deepeval login                       # Confident AI

# Jupyter
python -m ipykernel install --user --name myenv315
```

**Testing tips for LLMs**
- Use `temperature=0` for the app and the judge.
- Use thresholds such as `0.7`, never exact string equality.
- Put the LLM, embeddings and vector store in **session-scoped fixtures** so they are built once.
- Mark LLM tests `@pytest.mark.slow` / `@pytest.mark.llm` so quick runs can skip them: `pytest -m "not slow"`.
- LLMs are flaky, so use `--reruns`.
- Test **components** (retriever vs generator) separately to find the real failure.

---

## 13. Troubleshooting

| Problem | Fix |
|---------|-----|
| `PytestUnknownMarkWarning: Unknown pytest.mark.smoke` | Register the marker in the **active** `pytest.ini` (check `configfile:` in the pytest header). From `pytestlearning/` that is `pytestlearning/pytest.ini`, not the root one. |
| `collected 0 items` | File or function names must start with `test_`; check `testpaths` in `pytest.ini`. |
| `ERROR: file or directory not found` | Check the path relative to your current folder (`cd` first). |
| `ModuleNotFoundError: calc` | Run pytest from that folder, or add an empty `__init__.py`, or set `pythonpath = .` in `pytest.ini`. |
| `fixture 'xyz' not found` | Fixture name typo, or the `conftest.py` is not in a parent folder of the test. |
| Ollama `connection refused` | Start Ollama (`ollama serve`) and check `http://localhost:11434`. |
| DeepEval / RAGAS timeouts | Use a smaller model, `max_workers=1`, a larger `timeout`, `AsyncConfig(run_async=False)`. |
| Judge returns invalid JSON | Use a stronger judge (`qwen2.5:7b` or larger) with `temperature=0`. |
| HF model download is slow | First run downloads to `~/.cache/huggingface`; later runs are cached. |

---

Happy testing!
