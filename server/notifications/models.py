"""
Notification Domain: 알림, 수신자
ERD 기반.
"""
from django.db import models


class Notification(models.Model):
    """notification_id BIGSERIAL PK."""
    id = models.BigAutoField(primary_key=True, db_column='notification_id')
    target_meeting = models.ForeignKey(
        'meetings.Meeting',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        db_column='target_meeting_id'
    )
    category_code = models.CharField(max_length=50)  # NOTIFICATIONS_CATEGORY
    target_type_code = models.CharField(max_length=20)  # NOTIFICATIONS_TYPE
    title = models.CharField(max_length=200)
    content = models.TextField()
    target_url = models.CharField(max_length=255, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'notification'

    def __str__(self):
        return self.title


class NotificationRecipient(models.Model):
    """recipient_id BIGSERIAL PK. is_read, is_deleted boolean."""
    id = models.BigAutoField(primary_key=True, db_column='recipient_id')
    notification = models.ForeignKey(
        Notification,
        on_delete=models.CASCADE,
        db_column='notification_id'
    )
    user = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        db_column='user_id'
    )
    is_read = models.BooleanField(default=False)
    is_deleted = models.BooleanField(default=False)
    read_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'notification_recipient'
