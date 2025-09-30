from django.contrib import admin

from electronics_network.models import Factory, IndividualEntrepreneur, Product, RetailNetwork


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'model', 'market_launch')
    search_fields = ('title', 'model')


class NetworkBaseAdmin(admin.ModelAdmin):
    list_display = ('name', 'provider', 'arrears', 'created_at')
    list_filter = ('country', 'city')
    search_fields = ('name', 'country', 'city', 'email')
    readonly_fields = ('created_at',)

    @admin.action(description="Очистить задолженность перед поставщиком")
    def clear_arrears(self, request, queryset):
        """
        Admin action для очистки задолженности
        """
        updated_count = queryset.update(arrears=0)
        self.message_user(request, f"{updated_count} объектов очищено от задолженности")
    clear_arrears.short_description = "Очистить задолженность перед поставщиком"

    def provider_link(self, obj):
        """
        Настройка поля provider для отображения ссылки. Определение тип поставщика для правильной ссылки
        """
        if obj.provider:
            if isinstance(obj.provider, Factory):
                provider_type = "factory"
            elif isinstance(obj.provider, RetailNetwork):
                provider_type = "retailnetwork"
            else:
                provider_type = "individualentrepreneur"
            return (f'<a href="/admin/electronics_network/{provider_type}/{obj.provider.id}/change/">'
                    f'{obj.provider.name}</a>')
        return "Нет поставщика"
    provider_link.allow_tags = True
    provider_link.short_description = 'Поставщик'

    def get_list_display(self, request):
        """
        Переопределение метода get_list_display для добавления provider_link
        """
        base_list_display = list(self.list_display)
        if 'provider_link' not in base_list_display and hasattr(self, 'provider_link'):
            base_list_display.insert(1, 'provider_link')
        return base_list_display


@admin.register(Factory)
class FactoryAdmin(NetworkBaseAdmin):
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'email', 'country', 'city', 'street', 'house_number')
        }),
        ('Отношения', {
            'fields': ('provider', 'arrears')
        }),
        ('Информация о продуктах', {
            'fields': ('product',)
        }),
        ('Статистика', {
            'fields': ('created_at',)
        }),
    )

    list_display = ('name', 'country', 'city', 'arrears', 'created_at')


@admin.register(RetailNetwork)
class RetailNetworkAdmin(NetworkBaseAdmin):
    list_display = ('name', 'country', 'city', 'arrears', 'created_at')
    filter_horizontal = ('product',)


@admin.register(IndividualEntrepreneur)
class IndividualEntrepreneurAdmin(NetworkBaseAdmin):
    list_display = ('name', 'country', 'city', 'arrears', 'created_at')
    filter_horizontal = ('product',)
