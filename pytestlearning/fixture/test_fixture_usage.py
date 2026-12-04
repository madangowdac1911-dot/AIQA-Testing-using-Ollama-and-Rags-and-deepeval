import pytest;

@pytest.fixture
def user():
    return {"name": "Madan", "age": 25, "city": "Bangalore", "country": "India"}

def test_user_name(user):
    assert user["name"] == "Madan"
    assert user["age"] == 25
    assert user["city"] == "Bangalore"
    assert user["country"] == "India"
    print("User:", user)
    print("The test has passed")
    

def test_user_email(user):
    user["email"] = "madan@example.com"
    assert user["name"] == "Madan"
    assert user["email"] == "madan@example.com"
    print("User:", user)
    print("The test has passed")
    

def test_user_phone(user):
    user["phone"] = "1234567890"
    assert user["name"] == "Madan"
    assert user["phone"] == "1234567890"
    print("User:", user)
    print("The test has passed")

def test_user_city(user):
    assert user["city"] == "Bangalore"
    print("User:", user)
    print("The test has passed")
    