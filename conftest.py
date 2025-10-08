import pytest
import requests
import random
import string

BASE_URL = "https://stellarburgers.nomoreparties.site"

#Генерация почты
def generate_email():
    return f"user_{''.join(random.choices(string.ascii_letters + string.digits, k=8))}@test.com"


#Фикстура на создание уникального пользователя
@pytest.fixture
def create_user():
    email = generate_email()
    password = "Password"
    name = "TestUser"
    payload = {
        "email": email,
        "password": password,
        "name": name
    }
    response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
    response.raise_for_status()
    return payload

#Фикстура на логин
@pytest.fixture
def login_user(create_user):
    response = requests.post(f"{BASE_URL}/api/auth/login", json={
        "email": create_user["email"],
        "password": create_user["password"]
    })
    response.raise_for_status()
    token = response.json().get("accessToken")
    return token