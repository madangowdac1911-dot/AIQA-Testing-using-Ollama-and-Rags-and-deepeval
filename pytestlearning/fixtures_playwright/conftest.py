import pytest


@pytest.fixture(scope="session")
def broswer():
    print("setting up browser")
    b = {"name": "chrome", "version": "120","platform": "windows"}
    
    yield b
    
    print("tearing down browser")

@pytest.fixture(scope="module")
def page(broswer):
    print("setting up page with browser:", broswer["name"])
    p = {"url": "https://www.google.com", "title": "Google"}
    yield p
    
    print("tearing down page")