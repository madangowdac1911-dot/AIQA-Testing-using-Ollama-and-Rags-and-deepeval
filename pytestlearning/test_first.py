import pytest

def test_first():
    assert 1 == 1
    print("Hello from test_first")

def test_first_string_comparison():
    assert "Madan" =="Madan"
    assert "Mad" in "Madan"
    print("Hello from test_first_string_comparison")

def test_second_string_comparison():
    assert "Madan" != "Gowda"
    assert "Gowda" not in "Madan"
    print("Hello from test_second_string_comparison")
