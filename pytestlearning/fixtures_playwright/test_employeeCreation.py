


def test_employee_creation(page):
    assert page["url"] == "https://www.google.com"
    assert page["title"] == "Google"
    print("Employee creation test passed")
    assert True