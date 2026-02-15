from django.contrib import admin
from .models import Notification, NotificationRecipient


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'category_code', 'target_type_code', 'target_meeting', 'created_at')
    list_filter = ('category_code',)


@admin.register(NotificationRecipient)
class NotificationRecipientAdmin(admin.ModelAdmin):
    list_display = ('notification', 'user', 'is_read', 'is_deleted', 'read_at')
