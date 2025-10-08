import allure
import pytest
import requests
from conftest import BASE_URL, create_user

@allure.title("Вход под существующим пользователем")
def test_login_existing_user(create_user):
    with allure.step("Отправляем POST-запрос на логин"):
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": create_user["email"],
            "password": create_user["password"]
        })
    with allure.step("Проверяем, что вход успешный"):
        assert response.status_code == 200
        data = response.json()
        assert "accessToken" in data


@allure.title("Вход с неверной почтой")
def test_login_with_invalid_email():
    with allure.step("Отправляем запрос на логин с неверной почтой"):
        response = requests.post(f"{BASE_URL}/api/auth/login", json = {
            "email": "testtest@test.ru",
            "password": "Password"
        })
    with allure.step("Проверяем, что сервер выдал ошибку"):
        assert response.status_code == 401


@allure.title("Вход с неверным паролем")
def test_login_with_invalid_password(create_user):
    with allure.step("Отправляем запрос на логин с неверным паролем"):
        response = requests.post(f"{BASE_URL}/api/auth/login", json={
            "email": create_user["email"],
            "password": "12345"
        })
    with allure.step("Проверяем, что сервер вернул ошибку"):
        assert response.status_code == 401
