from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, HostProfile, UserInterest, UserDevice


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('user_uuid', 'email', 'nickname', 'mbti_code', 'created_at', 'deleted_at')
    list_filter = ('is_active', 'deleted_at')
    search_fields = ('email', 'nickname')
    ordering = ('-created_at',)
    readonly_fields = ('id', 'user_uuid', 'created_at', 'updated_at')
    fieldsets = BaseUserAdmin.fieldsets + (
        ('프로필', {'fields': ('occupation_code', 'mbti_code', 'nickname', 'gender', 'total_meetings')}),
        ('기타', {'fields': ('last_equipped_at', 'deleted_at')}),
    )


@admin.register(HostProfile)
class HostProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'host_nickname')
    search_fields = ('host_nickname',)


@admin.register(UserInterest)
class UserInterestAdmin(admin.ModelAdmin):
    list_display = ('user', 'interest_code')


@admin.register(UserDevice)
class UserDeviceAdmin(admin.ModelAdmin):
    list_display = ('user', 'os_code', 'created_at')
