import pytest

@pytest.mark.parametrize("browser, viewport", [
    ("chrome", "desktop"),
    ("firefox", "mobile"),
    ("safari", "tablet"),
])
def test_login_page(browser, viewport):
    print(f"Browser: {browser}")
    print(f"Viewport: {viewport}")
    assert True



@pytest.mark.parametrize("browser, [pytest.param('chrome', marks=pytest.mark.skip(reason='Chrome not supported'))]")
def test_login_page_skip(browser):
    print(f"Browser: {browser}")
    assert True