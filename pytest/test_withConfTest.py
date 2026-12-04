from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase
from deepeval.evaluate import evaluate

def test_without_model_in_conftest():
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


def test_with_actual_llm_app(llm_app):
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