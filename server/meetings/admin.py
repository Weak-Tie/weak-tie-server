from django.contrib import admin
from .models import Meeting, MeetingParticipant, MeetingRequest


@admin.register(Meeting)
class MeetingAdmin(admin.ModelAdmin):
    list_display = ('title', 'meeting_status', 'city_code', 'district_code', 'date')
    list_filter = ('meeting_status',)


@admin.register(MeetingParticipant)
class MeetingParticipantAdmin(admin.ModelAdmin):
    list_display = ('meeting', 'user', 'role_code', 'status_code')


@admin.register(MeetingRequest)
class MeetingRequestAdmin(admin.ModelAdmin):
    list_display = ('meeting', 'user', 'status_code', 'requested_at')
    list_filter = ('status_code',)
