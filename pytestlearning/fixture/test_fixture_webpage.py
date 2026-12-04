import pytest


@pytest.fixture
def page_detail():
    return {"url": "https://example.com", "title": "Example", "name": "Madan"}

@pytest.fixture
def environment_details():
    return {"env": "QA", "browser": "chrome"}

def test_fixture_hooks(page_detail, environment_details):
    print(page_detail)
    print(environment_details)
