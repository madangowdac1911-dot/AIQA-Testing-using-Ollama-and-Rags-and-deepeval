import pytest


def test_third():
    assert 1 == 1
    names = ["Madan", "Gowda", "AIQA"]
    assert "Madan" in names
    users1 = ["Madan", "Gowda", "AIQA"]
    users2 = ["Madan", "Gowda", "AIQA"]
    assert users1 == users2
    print("Users1:", users1)
    print("Users2:", users2)
    print("The test has passed")

def test_string_assertion():
    name = "Madan"
    assert name == "Madan"
    assert name.lower() == "madan"
    print("Name:", name)
    print("Lower name:", name.lower())

def test_floating_point_comparison():
    result = 0.1 + 0.2
    assert pytest.approx(result) == 0.3
    print("Result:", result)

class TestThird:

    def test_third_string_comparison(self):
        assert "Madan" == "Madan"
        assert "Mad" in "Madan"
        print("Hello from test_third_string_comparison")
        