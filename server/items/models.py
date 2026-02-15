"""
Item & Web3 Domain: 컨트랙트, 아이템, 인벤토리
ERD 기반.
"""
from django.db import models


class Contract(models.Model):
    """스마트 컨트랙트. contract_id SERIAL PK."""
    id = models.AutoField(primary_key=True, db_column='contract_id')
    address = models.CharField(max_length=42, unique=True)
    name = models.CharField(max_length=100)
    standard = models.CharField(max_length=20, default='ERC1155')  # CONTRACT_TOKEN_STANDARD
    network = models.CharField(max_length=50)
    deploy_block = models.BigIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'contract'

    def __str__(self):
        return f'{self.name} ({self.address[:10]}...)'


class Item(models.Model):
    """
    item_id SERIAL PK.
    layer_code(CHARACTER_LAYER), origin(ITEM_ORIGIN) 등.
    """
    id = models.AutoField(primary_key=True, db_column='item_id')
    layer_code = models.CharField(max_length=50)  # CHARACTER_LAYER
    item_name = models.CharField(max_length=100, default='Dummy')
    resource_path = models.CharField(max_length=255, null=True, blank=True)
    origin = models.CharField(max_length=3, default='DB')  # ITEM_ORIGIN
    contract = models.ForeignKey(
        Contract,
        on_delete=models.CASCADE,
        db_column='contract_id'
    )
    token_id = models.IntegerField(null=True, blank=True)
    total_stock = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = 'item'

    def __str__(self):
        return self.item_name


class UserInventory(models.Model):
    """
    inventory_id BIGSERIAL PK.
    quantity 없음 (ERD 기준).
    """
    id = models.BigAutoField(primary_key=True, db_column='inventory_id')
    user = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        db_column='user_id'
    )
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        db_column='item_id'
    )
    is_equipped = models.BooleanField(default=False)
    acquired_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'user_inventory'
