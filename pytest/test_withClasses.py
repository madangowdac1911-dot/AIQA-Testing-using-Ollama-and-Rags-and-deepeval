from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase
from deepeval.evaluate import evaluate
from deepeval import assert_test
from conftest import llm_app
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCaseParams

class TestAnswerRelevancy:
    def test_without_model_in_conftest(self):
        answer_relevancy_metric = AnswerRelevancyMetric()
        test_case = LLMTestCase(
            input="What is the capital of France?",
            actual_output="The capital of France is Paris.",
            retrieval_context=["The capital of France is Paris."]
        )
        answer_relevancy_metric.measure(test_case)
        print(answer_relevancy_metric.score)
        
        # Run evaluation
        evaluate(test_cases=[test_case], metrics=[answer_relevancy_metric])

    def test_with_actual_llm_app(self, llm_app):
        answer_relevancy_metric = AnswerRelevancyMetric()
        test_case = LLMTestCase(
            input="What is the capital of France?",
            actual_output=llm_app("What is the capital of France?"),
            retrieval_context=["The capital of France is Paris."],
            expected_output="The capital of France is Paris."
        )
        answer_relevancy_metric.measure(test_case)
        print(answer_relevancy_metric.score)

        # Run evaluation
        evaluate(test_cases=[test_case], metrics=[answer_relevancy_metric])

class TestRagApplication:
    def test_rag_application_with_conftest(self,rag_app):
        question = "What is the Model Context Protocol (MCP) and what is it used for?"
        test_case = LLMTestCase(
            input=question,
            actual_output=rag_app(question),
            expected_output="The Model Context Protocol (MCP) is a protocol that enables communication between AI models and external tools, allowing for the exchange of context and data."
        )
        # Run evaluation
        concise_metrics = GEval(
            name = "Concise",
            criteria = "Assess whether the actual output covers the same core idea and key facts "
                    "as the expected output. The actual output should mention the mcp standardize how LLms connect "
                    "to external data sources and tools and it acts like a USB-C port for AI applications",
            evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT, LLMTestCaseParams.EXPECTED_OUTPUT]
        )
        
        assert_test(test_case, [
            AnswerRelevancyMetric(),
            concise_metrics
        ], run_async=False)