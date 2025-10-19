import pytest
import requests
from helpers import *
from urls import Url


#Фикстура на создание уникального пользователя
@pytest.fixture
def create_user():
    email = generate_email()
    password = generate_password()
    name = generate_name()
    payload = {
        "email": email,
        "password": password,
        "name": name
    }
    response = requests.post(f"{Url.BASE_URL}/api/auth/register", json=payload)
    response.raise_for_status()
    return payload

#Фикстура на логин
@pytest.fixture
def login_user(create_user):
    response = requests.post(f"{Url.BASE_URL}/api/auth/login", json={
        "email": create_user["email"],
        "password": create_user["password"]
    })
    response.raise_for_status()
    token = response.json().get("accessToken")
    return token