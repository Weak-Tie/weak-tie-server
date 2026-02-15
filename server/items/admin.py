from django.contrib import admin
from .models import Contract, Item, UserInventory


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'network', 'standard')


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'contract', 'token_id')
    list_filter = ('contract',)


@admin.register(UserInventory)
class UserInventoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'item', 'is_equipped', 'acquired_at')
    list_filter = ('is_equipped',)
