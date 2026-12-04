from pathlib import Path

from dotenv import load_dotenv

# Load the project-root .env (CONFIDENT_API_KEY etc.) before importing deepeval
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

from deepeval.models import OllamaModel
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric

# Use the local Ollama model as the judge instead of OpenAI (no API credits needed)
ollama_model = OllamaModel(model="qwen2.5:3b", base_url="http://localhost:11434")

answer_relevancy_metric = AnswerRelevancyMetric(model=ollama_model)
test_case = LLMTestCase(
    input="who is the current president of the united states of America?",
    actual_output="The current president of the United States of America is Donald Trump.",
    retrieval_context=["The current president of the United States of America is Joe Biden."],
)

answer_relevancy_metric.measure(test_case)
print(answer_relevancy_metric.score)