import pytest
import allure
import requests
from urls import Url

class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ing(self, login_user):
        ing = [
    "60d3b41abdacab0026a733c6",
    "609646e4dc916e00276b2870"
]
        headers = {"Authorization": login_user}
        data = {"ingredients": ing}
        with allure.step("Отправляем запрос на создание заказа"):
            response = requests.post(f"{Url.BASE_URL}/api/orders", json=data, headers=headers)
        with allure.step("Проверяем, что заказ успешно создан"):
            assert response.status_code == 200
            response_data = response.json()
            assert 'name' in response_data
            assert 'order' in response_data


    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        ing = [
    "60d3b41abdacab0026a733c6",
    "609646e4dc916e00276b2870"
]
        data = {"ingredients": ing}
        with allure.step("Отправляем запрос на создание заказа без авторизации"):
            response = requests.post(f"{Url.BASE_URL}/api/orders", json=data)
        with allure.step("Проверяем,что заказ не создается"):
            assert response.status_code == 403
            response_data = response.json()
            assert response_data['success'] is False


    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ing(self, login_user):
        headers = {"Authorization": login_user}
        with allure.step("Отправляем запрос на создание заказа без ингредиентов"):
            response = requests.post(f"{Url.BASE_URL}/api/orders", json={"ingredients": []}, headers=headers)
        with allure.step("Проверяем, что сервер вернул ошибку"):
            assert response.status_code == 400
            data = response.json()
            assert data['success'] is False
            assert data['message'] is 'Ingredients ids must be provided'



    @allure.title("Создание заказа с невалидным хешем ингредиентов")
    def test_create_order_with_invalid_ing(self, login_user):
        headers = {"Authorization": login_user}
        invalid_ing = ["inginvalid"]
        with allure.step("Отправляем запрос на создание заказа с невалидным хешем ингредиента"):
            response = requests.post(f"{Url.BASE_URL}/api/orders", json={"ingredients": invalid_ing}, headers=headers)
        with allure.step("Првоеряем, что сервер вернул ошибку"):
            assert response.status_code == 500
            data = response.json()
            assert data['success'] is False