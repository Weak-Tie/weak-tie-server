"""
User Domain: 사용자, 기기, 관심사, 호스트 프로필
ERD: user_id SERIAL PK, user_uuid UUID
"""
import uuid
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


class UserManager(BaseUserManager):
    def create_user(self, email=None, password=None, **extra_fields):
        email = self.normalize_email(email) if email else None
        user = self.model(email=email, **extra_fields)
        if password:
            user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('email 필수')
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email=email, password=password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """
    user_id SERIAL PK, user_uuid UUID Unique.
    Soft Delete: deleted_at
    """
    id = models.AutoField(primary_key=True)  # user_id
    user_uuid = models.UUIDField(unique=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(max_length=150, unique=True, null=True, blank=True)
    name = models.CharField(max_length=50, null=True, blank=True)
    phone_number = models.CharField(max_length=20, null=True, blank=True)
    occupation_code = models.CharField(max_length=50, null=True, blank=True)  # OCCUPATION
    mbti_code = models.CharField(max_length=4, null=True, blank=True)
    nickname = models.CharField(max_length=50, null=True, blank=True)
    total_meetings = models.IntegerField(default=0)
    gender = models.CharField(max_length=50, null=True, blank=True)  # GENDER
    role = models.CharField(max_length=50, default='COMMON_USER')  # USER_ROLE
    last_equipped_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    objects = UserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        db_table = 'user'

    def __str__(self):
        return str(self.email)


class HostProfile(models.Model):
    """
    host_id PK = user_id FK (1:1).
    host_charactor_image, host_nickname, comments
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        primary_key=True,
        db_column='host_id'
    )
    host_charactor_image = models.CharField(max_length=255, null=True, blank=True)
    host_nickname = models.CharField(max_length=50, null=True, blank=True)
    comments = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'host_profile'

    def __str__(self):
        return str(self.host_nickname)


class UserInterest(models.Model):
    """유저 관심사. INTEREST 코드 참조."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='user_id')
    interest_code = models.CharField(max_length=50)

    class Meta:
        db_table = 'user_interest'


class UserDevice(models.Model):
    """Push 알림용 FCM 토큰. device_id SERIAL PK."""
    id = models.AutoField(primary_key=True, db_column='device_id')
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_column='user_id')
    fcm_token = models.CharField(max_length=255)
    os_code = models.CharField(max_length=3)  # OS_TYPE: IOS, AND 등
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'user_device'
