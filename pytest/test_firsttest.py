from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase
from deepeval.evaluate import evaluate

def test_with_localModel_defined(judge_model):
    answer_relevancy_metric = AnswerRelevancyMetric(model=judge_model)
    test_case = LLMTestCase(
        input="What is the capital of France?",
        actual_output="The capital of France is Paris.",
        retrieval_context=["The capital of France is Paris."]
    )
    answer_relevancy_metric.measure(test_case)
    print(answer_relevancy_metric.score)
    
    # Run evaluation
    evaluate(test_cases=[test_case], metrics=[answer_relevancy_metric])


def test_without_localModel_defined():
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