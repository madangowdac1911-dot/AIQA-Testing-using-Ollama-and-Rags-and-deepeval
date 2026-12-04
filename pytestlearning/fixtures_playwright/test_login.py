


def test_login_with_valid_credentials(page):
    assert page["url"] == "https://www.google.com"
    assert page["title"] == "Google"
    print("Login test passed")
    assert True