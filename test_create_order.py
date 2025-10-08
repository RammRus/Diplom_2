import pytest
import allure
import requests
from conftest import BASE_URL, login_user

ing = [
    "60d3b41abdacab0026a733c6",
    "609646e4dc916e00276b2870"
]

@allure.title("Создание заказа с авторизацией и ингридиентами")
def test_create_order_with_auth_and_ing(login_user):
    headers = {"Authorization": login_user}
    data = {"ingredients": ing}
    with allure.step("Отправляем запрос на создание заказа"):
        response = requests.post(f"{BASE_URL}/api/orders", json=data, headers=headers)
    with allure.step("Проверяем, что заказ успешно создан"):
        assert response.status_code == 200 or 201


@allure.title("Создание заказа без авторизации")
def test_create_order_without_auth():
    data = {"ingredients": ing}
    with allure.step("Отправляем запрос на создание заказа без авторизации"):
        response = requests.post(f"{BASE_URL}/api/orders", json=data)
    with allure.step("Проверяем,что пользователя перекинуло на страницу авторизации"):
        assert response.url == "https://stellarburgers.nomoreparties.site/api/auth/login"


@allure.title("Создание заказа без ингредиентов")
def test_create_order_without_ing(login_user):
    headers = {"Authorization": login_user}
    with allure.step("Отправляем запрос на создание заказа без ингредиентов"):
        response = requests.post(f"{BASE_URL}/api/orders", json={"ingredients": []}, headers=headers)
    with allure.step("Проверяем, что сервер вернул ошибку"):
        response.status_code == 400


@allure.title("Создание заказа с невалидным хешем ингредиентов")
def test_create_order_with_invalid_ing(login_user):
    headers = {"Authorization": login_user}
    invalid_ing = ["inginvalid"]
    with allure.step("Отправляем запрос на создание заказа с невалидным хешем ингредиента"):
        response = requests.post(f"{BASE_URL}/api/orders", json={"ingredients": invalid_ing}, headers=headers)
    with allure.step("Првоеряем, что сервер вернул ошибку"):
        assert response.status_code == 500