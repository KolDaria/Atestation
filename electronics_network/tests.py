import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from electronics_network.models import Factory, IndividualEntrepreneur, Product, RetailNetwork
from users.models import User


@pytest.fixture
def create_user(db):
    """
    Фикстура для создания пользователя
    """
    def make_user(**kwargs):
        return User.objects.create_user(**kwargs)
    return make_user


class ProductAPITests(APITestCase):

    def setUp(self):
        """
        Настройка перед тестами
        """
        self.user = User.objects.create_user(email='testuser2@mail.com', password='testpassword',
                                             is_staff=True, is_active=True)
        self.client.force_authenticate(user=self.user)
        self.product_url = reverse('electronics_network:product_list')

    def test_product_list(self):
        """
        Получение списка продуктов
        """
        Product.objects.create(title="Test Product 1", model="Model 1", market_launch="2023-01-01")
        Product.objects.create(title="Test Product 2", model="Model 2", market_launch="2023-02-01")

        response = self.client.get(self.product_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]['title'], "Test Product 1")

    def test_create_product(self):
        """
        Создание нового продукта
        """
        data = {
            "title": "New Product",
            "model": "Model X",
            "market_launch": "2023-03-01"
        }
        response = self.client.post(self.product_url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 1)
        self.assertEqual(Product.objects.first().title, "New Product")

    def test_retrieve_product(self):
        """
        Получение определенного продукта
        """
        product = Product.objects.create(title="Retrieve Product", model="Model Y", market_launch="2023-04-01")
        url = reverse('electronics_network:product_retrieve_update_destroy', kwargs={'pk': product.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data['title'], "Retrieve Product")

    def test_update_product(self):
        """
        Обновление продукта
        """
        product = Product.objects.create(title="Update Product", model="Model Z", market_launch="2023-05-01")
        url = reverse('electronics_network:product_retrieve_update_destroy', kwargs={'pk': product.pk})
        data = {"title": "Updated Product", "model": "Model Z", "market_launch": "2023-05-01"}
        response = self.client.put(url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        product.refresh_from_db()
        self.assertEqual(product.title, "Updated Product")

    def test_delete_product(self):
        """
        Удаление продукта
        """
        product = Product.objects.create(title="Delete Product", model="Model W", market_launch="2023-06-01")
        url = reverse('electronics_network:product_retrieve_update_destroy', kwargs={'pk': product.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Product.objects.count(), 0)


class FactoryAPITests(APITestCase):

    def setUp(self):
        """
        Настройка перед тестами
        """
        self.user = User.objects.create_user(email='testuser2@mail.com', password='testpassword',
                                             is_staff=True, is_active=True)
        self.client.force_authenticate(user=self.user)
        self.factory_url = reverse('electronics_network:factory_list_create')

    def test_factory_list(self):
        """
        Получение списка заводов
        """
        Factory.objects.create(name="Test Factory 1", email="factory1@example.com",
                               country="USA", city="New York", street="Street 1", house_number="1")
        Factory.objects.create(name="Test Factory 2", email="factory2@example.com",
                               country="Canada", city="Toronto", street="Street 2", house_number="2")

        response = self.client.get(self.factory_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]['name'], "Test Factory 1")

    def test_create_factory(self):
        """
        Создание нового завода
        """
        data = {
            "name": "New Factory",
            "email": "newfactory@example.com",
            "country": "Germany",
            "city": "Berlin",
            "street": "Street 3",
            "house_number": "3"
        }
        response = self.client.post(self.factory_url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Factory.objects.count(), 1)
        self.assertEqual(Factory.objects.first().name, "New Factory")

    def test_retrieve_factory(self):
        """
        Получение определенного завода
        """
        factory = Factory.objects.create(name="Retrieve Factory", email="retrieve@example.com",
                                         country="France", city="Paris", street="Street 4", house_number="4")
        url = reverse('electronics_network:factory_retrieve_update_destroy', kwargs={'pk': factory.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data['name'], "Retrieve Factory")

    def test_update_factory(self):
        """
        Обновление конкретного завода
        """
        factory = Factory.objects.create(name="Update Factory", email="update@example.com",
                                         country="UK", city="London", street="Street 5", house_number="5")
        url = reverse('electronics_network:factory_retrieve_update_destroy', kwargs={'pk': factory.pk})
        data = {
            "name": "Updated Factory",
            "email": "updated@example.com",
            "country": "Spain",
            "city": "Madrid",
            "street": "Street 6",
            "house_number": "6"
        }
        response = self.client.put(url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        factory.refresh_from_db()
        self.assertEqual(factory.name, "Updated Factory")

    def test_delete_factory(self):
        """
        Удаление завода
        """
        factory = Factory.objects.create(name="Delete Factory", email="delete@example.com",
                                         country="Italy", city="Rome", street="Street 7", house_number="7")
        url = reverse('electronics_network:factory_retrieve_update_destroy', kwargs={'pk': factory.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Factory.objects.count(), 0)


class RetailNetworkAPITests(APITestCase):

    def setUp(self):
        """
        Настройка перед тестами
        """
        self.user = User.objects.create_user(email='testuser2@mail.com', password='testpassword',
                                             is_staff=True, is_active=True)
        self.client.force_authenticate(user=self.user)
        self.retailnetwork_url = reverse('electronics_network:retailnetwork_list_create')

    def test_retailnetwork_list(self):
        """
        Получение списка розничных сетей
        """
        RetailNetwork.objects.create(name="Test Retail 1", email="retail1@example.com",
                                     country="USA", city="New York", street="Street 1", house_number="1")
        RetailNetwork.objects.create(name="Test Retail 2", email="retail2@example.com",
                                     country="Canada", city="Toronto", street="Street 2", house_number="2")

        response = self.client.get(self.retailnetwork_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]['name'], "Test Retail 1")

    def test_create_retailnetwork(self):
        """
        Создание новой розничной сети
        """
        data = {
            "name": "New Retail",
            "email": "newretail@example.com",
            "country": "Germany",
            "city": "Berlin",
            "street": "Street 3",
            "house_number": "3"
        }
        response = self.client.post(self.retailnetwork_url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(RetailNetwork.objects.count(), 1)
        self.assertEqual(RetailNetwork.objects.first().name, "New Retail")

    def test_retrieve_retailnetwork(self):
        """
        Получение определенной розничной сети
        """
        retailnetwork = RetailNetwork.objects.create(name="Retrieve Retail", email="retrieve@example.com",
                                                     country="France", city="Paris", street="Street 4",
                                                     house_number="4")
        url = reverse('electronics_network:retailnetwork_retrieve_update_destroy',
                      kwargs={'pk': retailnetwork.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data['name'], "Retrieve Retail")

    def test_update_retailnetwork(self):
        """
        Обновление конкретной розничной сети
        """
        retailnetwork = RetailNetwork.objects.create(name="Update Retail", email="update@example.com",
                                                     country="UK", city="London", street="Street 5", house_number="5")
        url = reverse('electronics_network:retailnetwork_retrieve_update_destroy',
                      kwargs={'pk': retailnetwork.pk})
        data = {
            "name": "Updated Retail",
            "email": "updated@example.com",
            "country": "Spain",
            "city": "Madrid",
            "street": "Street 6",
            "house_number": "6"
        }
        response = self.client.put(url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        retailnetwork.refresh_from_db()
        self.assertEqual(retailnetwork.name, "Updated Retail")

    def test_delete_retailnetwork(self):
        """
        Удаление розничной сети
        """
        retailnetwork = RetailNetwork.objects.create(name="Delete Retail", email="delete@example.com",
                                                     country="Italy", city="Rome", street="Street 7", house_number="7")
        url = reverse('electronics_network:retailnetwork_retrieve_update_destroy',
                      kwargs={'pk': retailnetwork.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(RetailNetwork.objects.count(), 0)


class IndividualEntrepreneurAPITests(APITestCase):

    def setUp(self):
        """
        Настройка перед тестами
        """
        self.user = User.objects.create_user(email='testuser2@mail.com', password='testpassword',
                                             is_staff=True, is_active=True)
        self.client.force_authenticate(user=self.user)
        self.individualentrepreneur_url = reverse('electronics_network:individualentrepreneur_list_create')

    def test_individualentrepreneur_list(self):
        """
        Получение списка ИП
        """
        IndividualEntrepreneur.objects.create(name="Test IE 1", email="ie1@example.com",
                                              country="USA", city="New York", street="Street 1", house_number="1")
        IndividualEntrepreneur.objects.create(name="Test IE 2", email="ie2@example.com",
                                              country="Canada", city="Toronto", street="Street 2", house_number="2")

        response = self.client.get(self.individualentrepreneur_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]['name'], "Test IE 1")

    def test_create_individualentrepreneur(self):
        """
        Создание нового ИП
        """
        data = {
            "name": "New IE",
            "email": "newie@example.com",
            "country": "Germany",
            "city": "Berlin",
            "street": "Street 3",
            "house_number": "3"
        }
        response = self.client.post(self.individualentrepreneur_url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(IndividualEntrepreneur.objects.count(), 1)
        self.assertEqual(IndividualEntrepreneur.objects.first().name, "New IE")

    def test_retrieve_individualentrepreneur(self):
        """
        Получение конкретного ИП
        """
        individualentrepreneur = IndividualEntrepreneur.objects.create(name="Retrieve IE",
                                                                       email="retrieve@example.com",
                                                                       country="France", city="Paris",
                                                                       street="Street 4", house_number="4")
        url = reverse('electronics_network:individualentrepreneur_retrieve_update_destroy',
                      kwargs={'pk': individualentrepreneur.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertEqual(data['name'], "Retrieve IE")

    def test_update_individualentrepreneur(self):
        """
        Обновление определенного ИП
        """
        individualentrepreneur = IndividualEntrepreneur.objects.create(name="Update IE", email="update@example.com",
                                                                       country="UK", city="London", street="Street 5",
                                                                       house_number="5")
        url = reverse('electronics_network:individualentrepreneur_retrieve_update_destroy',
                      kwargs={'pk': individualentrepreneur.pk})
        data = {
            "name": "Updated IE",
            "email": "updated@example.com",
            "country": "Spain",
            "city": "Madrid",
            "street": "Street 6",
            "house_number": "6"
        }
        response = self.client.put(url, data=data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        individualentrepreneur.refresh_from_db()
        self.assertEqual(individualentrepreneur.name, "Updated IE")

    def test_delete_individualentrepreneur(self):
        """
        Удаление ИП
        """
        individualentrepreneur = IndividualEntrepreneur.objects.create(name="Delete IE", email="delete@example.com",
                                                                       country="Italy", city="Rome", street="Street 7",
                                                                       house_number="7")
        url = reverse('electronics_network:individualentrepreneur_retrieve_update_destroy',
                      kwargs={'pk': individualentrepreneur.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(IndividualEntrepreneur.objects.count(), 0)
