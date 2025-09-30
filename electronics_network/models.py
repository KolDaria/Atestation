from django.db import models


class NetworkBase(models.Model):
    """
    Базовая модель для всей сети.
    """
    name = models.CharField(
        max_length=200,
        verbose_name="Название",
        help_text="Введите наименование",
    )
    email = models.EmailField(
        verbose_name="Email",
        help_text="Введите email",
    )
    country = models.CharField(
        max_length=100,
        verbose_name="Страна",
        help_text="Введите страну",
    )
    city = models.CharField(
        max_length=100,
        verbose_name="Город",
        help_text="Введите город",
    )
    street = models.CharField(
        max_length=200,
        verbose_name="Улица",
        help_text="Введите улицу",
    )
    house_number = models.CharField(
        max_length=50,
        verbose_name="Номер дома",
        help_text="Введите номер дома",
    )
    provider = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='providers',
        verbose_name="Поставщик",
    )
    arrears = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0.00,
        verbose_name="Задолженность перед поставщиком",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Время создания",
    )

    def __str__(self):
        return self.name

    class Meta:
        abstract = True


class Product(models.Model):
    """
    Модель продукта
    """
    title = models.CharField(
        max_length=200,
        verbose_name="Название",
        help_text="Введите наименование продукта",
    )
    model = models.CharField(
        max_length=200,
        verbose_name="Модель",
        help_text="Введите модель",
    )
    market_launch = models.DateField(
        verbose_name="Дата выхода на рынок",
        help_text="Введите дату выхода продукта на рынок",
    )

    def __str__(self):
        return f'{self.title} ({self.model})'

    class Meta:
        verbose_name = "Продукт"
        verbose_name_plural = "Продукты"


class Factory(NetworkBase):
    """
    Завод (уровень 0)
    """
    class Meta:
        verbose_name = "Завод"
        verbose_name_plural = "Заводы"


class RetailNetwork(NetworkBase):
    """
    Розничная сеть
    """
    product = models.ManyToManyField(
        Product,
        related_name='retail_networks',
        blank=True,
        verbose_name="Продукты",
    )

    class Meta:
        verbose_name = "Розничная сеть"
        verbose_name_plural = "Розничные сети"


class IndividualEntrepreneur(NetworkBase):
    """
    Индивидуальный предприниматель
    """
    product = models.ManyToManyField(
        Product,
        related_name='individual_entrepreneurs',
        blank=True,
        verbose_name="Продукты",
    )

    class Meta:
        verbose_name = "Индивидуальный предприниматель"
        verbose_name_plural = "Индивидуальные предприниматели"
