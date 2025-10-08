import pytest
import allure
import requests
from conftest import BASE_URL

@allure.title("Создание уникального пользователя")
def test_create_unique_user(create_user):
    with allure.step("Отправляем POST-запрос на регистрацию уникального пользователя"):
        response = requests.post(f"{BASE_URL}/api/auth/register", json=create_user)
    with allure.step("Проверяем статус код"):
        assert response.status_code == 200
    with allure.step("Проверяем, что пользователь создан, и его данные"):
        data = response.json()
        assert data["success"] is True
        assert "user" in data


@allure.title("Создание уже зарегистрированного пользователя")
def test_create_existing_user(create_user):
    with allure.step("Отправляем POST-запрос на регистрацию уже существующего пользователя"):
        response = requests.post(f"{BASE_URL}/api/auth/register", json=create_user)
    with allure.step("Првоеряем, что не удалось зарегистрировать пользователя"):
        assert response.status_code == 403

@allure.title("Создание пользователя с пропущенным обязательным полем email")
def test_create_user_without_email():
    payload = {
        "password": "password",
        "name": "Name"
    }
    with allure.step("Отправляем POST-запрос без email"):
        response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
    with allure.step("Проверяем, что сервер вернул ошибку"):
        assert response.status_code == 403


@allure.title("Создание пользователя с пропущенным обязательным полем имя")
def test_create_user_without_name():
    payload = {
        "email": "test-email@yandex.ru",
        "password": "password"
    }
    with allure.step("Отправляем POST-запрос без имени"):
        response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
    with allure.step("Проверяем, что сервер вернул ошибку"):
        assert response.status_code == 403


@allure.title("Создание пользователя с пропущенным обязательным полем пароль")
def test_create_user_without_password():
    payload = {
        "email": "test-email@yandex.ru",
        "name": "NAME"
    }
    with allure.step("Отправляем POST-запрос без пароля"):
        response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)
    with allure.step("Проверяем, что сервер вернул ошибку"):
        assert response.status_code == 403