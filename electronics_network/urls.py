from django.urls import path

from electronics_network.apps import ElectronicsNetworkConfig
from electronics_network.views import (FactoryListCreate, FactoryRetrieveUpdateDestroy,
                                       IndividualEntrepreneurListCreate, IndividualEntrepreneurRetrieveUpdateDestroy,
                                       ProductList, ProductRetrieveUpdateDestroy, RetailNetworkListCreate,
                                       RetailNetworkRetrieveUpdateDestroy)

app_name = ElectronicsNetworkConfig.name

urlpatterns = [
    # Продукты
    path('products/', ProductList.as_view(), name='product_list'),
    path('products/<int:pk>/', ProductRetrieveUpdateDestroy.as_view(), name='product_retrieve_update_destroy'),

    # Заводы
    path('factories/', FactoryListCreate.as_view(), name='factory_list_create'),
    path('factories/<int:pk>/', FactoryRetrieveUpdateDestroy.as_view(), name='factory_retrieve_update_destroy'),

    # Розничные сети
    path('retailnetworks/', RetailNetworkListCreate.as_view(), name='retailnetwork_list_create'),
    path('retailnetworks/<int:pk>/', RetailNetworkRetrieveUpdateDestroy.as_view(),
         name='retailnetwork_retrieve_update_destroy'),

    # Индивидуальные предприниматели
    path('individualentrepreneurs/', IndividualEntrepreneurListCreate.as_view(),
         name='individualentrepreneur_list_create'),
    path('individualentrepreneurs/<int:pk>/', IndividualEntrepreneurRetrieveUpdateDestroy.as_view(),
         name='individualentrepreneur_retrieve_update_destroy'),
]
