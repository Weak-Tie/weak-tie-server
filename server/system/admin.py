from django.contrib import admin
from .models import (
    CommonCodeGroup,
    CommonCode,
    IntegratedLog,
)


@admin.register(CommonCodeGroup)
class CommonCodeGroupAdmin(admin.ModelAdmin):
    list_display = ('group_code', 'group_name')
    search_fields = ('group_code', 'group_name')


@admin.register(CommonCode)
class CommonCodeAdmin(admin.ModelAdmin):
    list_display = ('group_code', 'code', 'code_name', 'sort_order', 'is_used')
    list_filter = ('group_code', 'is_used')
    search_fields = ('code', 'code_name')
    ordering = ('group_code', 'sort_order', 'code')
    autocomplete_fields = ('group_code',)


@admin.register(IntegratedLog)
class IntegratedLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'group_code', 'action_code', 'level_code', 'created_at')
    list_filter = ('group_code',)
    readonly_fields = ('group_code', 'action_code', 'level_code', 'before_data', 'after_data', 'ip_address', 'created_at')
