from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics
from rest_framework.permissions import IsAuthenticated

from electronics_network.models import Factory, IndividualEntrepreneur, Product, RetailNetwork
from electronics_network.permissions import IsOwner
from electronics_network.serializers import (FactorySerializers, FactoryUpdateSerializers,
                                             IndividualEntrepreneurSerializers,
                                             IndividualEntrepreneurUpdateSerializers, ProductSerializers,
                                             RetailNetworkSerializers, RetailNetworkUpdateSerializers)


class ProductList(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    permission_classes = [IsAuthenticated, IsOwner]
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ('title', 'model')
    filterset_fields = ('market_launch', )


class ProductRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    permission_classes = [IsAuthenticated, IsOwner]


class FactoryListCreate(generics.ListCreateAPIView):
    queryset = Factory.objects.all()
    serializer_class = FactorySerializers
    permission_classes = [IsAuthenticated, IsOwner]
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ('name', 'country', 'city')
    filterset_fields = ('country',)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return FactorySerializers
        return FactorySerializers


class FactoryRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Factory.objects.all()
    serializer_class = FactorySerializers
    permission_classes = [IsAuthenticated, IsOwner]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return FactoryUpdateSerializers
        return FactorySerializers


class RetailNetworkListCreate(generics.ListCreateAPIView):
    queryset = RetailNetwork.objects.all()
    serializer_class = RetailNetworkSerializers
    permission_classes = [IsAuthenticated, IsOwner]
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ('name', 'country', 'city')
    filterset_fields = ('country',)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return RetailNetworkSerializers
        return RetailNetworkSerializers


class RetailNetworkRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = RetailNetwork.objects.all()
    serializer_class = RetailNetworkSerializers
    permission_classes = [IsAuthenticated, IsOwner]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return RetailNetworkUpdateSerializers
        return RetailNetworkSerializers


class IndividualEntrepreneurListCreate(generics.ListCreateAPIView):
    queryset = IndividualEntrepreneur.objects.all()
    serializer_class = IndividualEntrepreneurSerializers
    permission_classes = [IsAuthenticated, IsOwner]
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ('name', 'country', 'city')
    filterset_fields = ('country',)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return IndividualEntrepreneurSerializers
        return IndividualEntrepreneurSerializers


class IndividualEntrepreneurRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = IndividualEntrepreneur.objects.all()
    serializer_class = IndividualEntrepreneurSerializers
    permission_classes = [IsAuthenticated, IsOwner]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return IndividualEntrepreneurUpdateSerializers
        return IndividualEntrepreneurSerializers
