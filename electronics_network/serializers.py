from rest_framework import serializers

from electronics_network.models import Factory, IndividualEntrepreneur, Product, RetailNetwork


class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class NetworkBaseSerializers(serializers.ModelSerializer):
    class Meta:
        model = None
        fields = '__all__'
        read_only_fields = ('arrears', 'created_at')


class FactorySerializers(NetworkBaseSerializers):
    class Meta:
        model = Factory
        fields = '__all__'
        read_only_fields = ('arrears', 'created_at')


class RetailNetworkSerializers(NetworkBaseSerializers):
    products = ProductSerializers(many=True, read_only=True)

    class Meta:
        model = RetailNetwork
        fields = '__all__'
        read_only_fields = ('arrears', 'created_at')


class IndividualEntrepreneurSerializers(NetworkBaseSerializers):
    products = ProductSerializers(many=True, read_only=True)

    class Meta:
        model = IndividualEntrepreneur
        fields = '__all__'
        read_only_fields = ('arrears', 'created_at')


class ProviderUpdateSerializers(serializers.ModelSerializer):
    """
    Сериализатор для обновления данных не связанных с долгом
    """
    class Meta:
        model = None
        fields = ('name', 'email', 'country', 'city', 'street', 'house_number')


class FactoryUpdateSerializers(ProviderUpdateSerializers):
    class Meta:
        model = Factory
        fields = ('name', 'email', 'country', 'city', 'street', 'house_number')


class RetailNetworkUpdateSerializers(ProviderUpdateSerializers):
    class Meta:
        model = RetailNetwork
        fields = ('name', 'email', 'country', 'city', 'street', 'house_number')


class IndividualEntrepreneurUpdateSerializers(ProviderUpdateSerializers):
    class Meta:
        model = IndividualEntrepreneur
        fields = ('name', 'email', 'country', 'city', 'street', 'house_number')
