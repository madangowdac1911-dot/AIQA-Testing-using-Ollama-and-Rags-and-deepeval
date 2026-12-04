import pytest
import os

@pytest.mark.skip(reason="Skipping this test for now")
def test_example():
    assert 1 ==1 
    print(f"The test is to understand the markers")

@pytest.mark.xfail(reason="This test is expected to fail")
def test_xfail():
    assert 1 == 2
    print("This test is expected to fail")


@pytest.mark.smoke
@pytest.mark.regression
def test_setting_user():
    assert 1 == 1
    print("This is a smoke and regression test for setting user")

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.slow
def test_setting_admin_user():
    assert 1 == 1
    print("This is a smoke and regression test for setting admin user")


@pytest.mark.skipif(os.getenv("open_AI_key") == "prod", reason="Skipping this test in production environment")
def test_api_key():
    assert 1 == 1
    print("This APi key is available")



