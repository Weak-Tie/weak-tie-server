"""
System Domain: 코드 그룹, 공통 코드, 시스템 코드, 통합 로그(Audit Log)
"""
from django.db import models


class CommonCodeGroup(models.Model):
    """코드 그룹. common_code의 상위."""
    group_code = models.CharField(max_length=50, primary_key=True)
    group_name = models.CharField(max_length=150)

    class Meta:
        db_table = 'common_code_group'

    def __str__(self):
        return str(self.group_name)


class SystemCodeGroup(models.Model):
    """시스템 코드 그룹."""
    group_code = models.CharField(max_length=50, primary_key=True)
    group_name = models.CharField(max_length=150)

    class Meta:
        db_table = 'system_code_group'

    def __str__(self):
        return str(self.group_name)


class CommonCode(models.Model):
    """
    공통 코드. (code, group_code) 복합 유니크.
    common_code_group 참조.
    """
    code = models.CharField(max_length=50)
    group_code = models.ForeignKey(
        CommonCodeGroup,
        on_delete=models.CASCADE,
        db_column='group_code',
        to_field='group_code'
    )
    code_name = models.CharField(max_length=150)
    sort_order = models.IntegerField(default=0)
    is_used = models.BooleanField(default=True)

    class Meta:
        db_table = 'common_code'
        constraints = [
            models.UniqueConstraint(
                fields=['code', 'group_code'],
                name='common_code_code_group_uniq'
            )
        ]
        ordering = ['group_code', 'sort_order', 'code']

    def __str__(self):
        return f'{self.group_code}:{self.code} - {self.code_name}'


class SystemCode(models.Model):
    """
    시스템 코드. (code, group_code) 복합 유니크.
    system_code_group 참조.
    """
    code = models.CharField(max_length=50)
    group_code = models.ForeignKey(
        SystemCodeGroup,
        on_delete=models.CASCADE,
        db_column='group_code',
        to_field='group_code'
    )
    code_name = models.CharField(max_length=150)
    sort_order = models.IntegerField(default=0)
    is_used = models.BooleanField(default=True)

    class Meta:
        db_table = 'system_code'
        constraints = [
            models.UniqueConstraint(
                fields=['code', 'group_code'],
                name='system_code_code_group_uniq'
            )
        ]
        ordering = ['group_code', 'sort_order', 'code']

    def __str__(self):
        return f'{self.group_code}:{self.code} - {self.code_name}'


class IntegratedLog(models.Model):
    """
    통합 Audit Log. JSONB 사용.
    """
    id = models.BigAutoField(primary_key=True, db_column='log_id')
    group_code = models.CharField(max_length=50)  # LOG_GROUP
    action_code = models.CharField(max_length=50)  # LOG_ACTION
    level_code = models.CharField(max_length=50, default='INFO')  # LOG_LEVEL
    before_data = models.JSONField(null=True, blank=True)
    after_data = models.JSONField(null=True, blank=True)
    ip_address = models.CharField(max_length=45, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'integrated_log'
        ordering = ['-created_at']
