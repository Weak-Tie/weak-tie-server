"""
Meeting Domain: 모임, 참가자, 참가 신청
ERD 기반.
"""
from django.db import models


class Meeting(models.Model):
    """
    meeting_id SERIAL PK, host_id FK to user.
    """
    id = models.AutoField(primary_key=True, db_column='meeting_id')
    host = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        db_column='host_id'
    )
    type_code = models.CharField(max_length=50, default='COMMON_MEETING')  # MEETING_TYPE
    meeting_status = models.CharField(max_length=50)
    title = models.CharField(max_length=200, null=True, blank=True)
    content = models.TextField(null=True, blank=True)
    date = models.DateField(null=True, blank=True)
    time = models.TimeField(null=True, blank=True)
    country_code = models.CharField(max_length=2, default='KR')  # ISO 3166-1 alpha-2
    city_code = models.CharField(max_length=50)
    district_code = models.CharField(max_length=50)
    address_detail = models.CharField(max_length=255, null=True, blank=True)
    latitude = models.DecimalField(max_digits=10, decimal_places=8, null=True, blank=True)
    longitude = models.DecimalField(max_digits=11, decimal_places=8, null=True, blank=True)
    min_participants = models.SmallIntegerField(default=1)
    max_participants = models.SmallIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'meeting'

    def __str__(self):
        return self.title or f'Meeting #{self.id}'


class MeetingParticipant(models.Model):
    """
    participant_id(FK user) + meeting_id 복합 유니크.
    Django는 복합 PK 미지원으로 id 사용.
    """
    meeting = models.ForeignKey(
        Meeting,
        on_delete=models.CASCADE,
        db_column='meeting_id'
    )
    user = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        db_column='participant_id'
    )
    role_code = models.CharField(max_length=50, default='COMMON')  # USER_ROLE
    status_code = models.CharField(max_length=50, default='JOINED')  # PARTIPICIPANT_STATUS
    joined_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'meeting_participant'
        constraints = [
            models.UniqueConstraint(
                fields=['meeting', 'user'],
                name='meeting_participant_meeting_user_uniq'
            )
        ]


class MeetingRequest(models.Model):
    """참가 신청. participant_id = 신청자 user_id."""
    id = models.AutoField(primary_key=True, db_column='request_id')
    user = models.ForeignKey(
        'users.User',
        on_delete=models.CASCADE,
        db_column='participant_id'
    )
    meeting = models.ForeignKey(Meeting, on_delete=models.CASCADE, db_column='meeting_id')
    comment = models.TextField(null=True, blank=True)
    status_code = models.CharField(max_length=50, default='PENDING')  # MEETING_REQUEST_STATUS
    requested_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'meeting_request'

