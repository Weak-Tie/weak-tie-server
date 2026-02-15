# Generated manually

from django.db import migrations


def seed_system_codes(apps, schema_editor):
    """시스템 코드 그룹 및 시스템 코드 시드."""
    SystemCodeGroup = apps.get_model('system', 'SystemCodeGroup')
    SystemCode = apps.get_model('system', 'SystemCode')

    groups_and_codes = [
        # 1. User & Auth
        ('GENDER', '성별', [
            ('MALE', '남성', 1),
            ('FEMALE', '여성', 2),
            ('OTHER', '기타', 3),
        ]),
        ('USER_ROLE', '유저 권한', [
            ('ADMIN', '시스템 관리자', 1),
            ('HOST', '모임 전문 호스트', 2),
            ('COMMON', '일반 유저', 3),
            ('MANAGER', '운영 매니저', 4),
        ]),
        ('OS_TYPE', '디바이스 OS', [
            ('AOS', '안드로이드', 1),
            ('IOS', '아이폰 (iOS)', 2),
            ('WIN', '윈도우', 3),
        ]),
        # 2. Meeting Domain
        ('MEETING_TYPE', '모임 유형', [
            ('COMMON_MEETING', '일반 유저가 개설한 모임', 1),
            ('HOST_MEETING', '검증된 전문 호스트가 개설한 모임', 2),
        ]),
        ('MEETING_STATUS', '모임 상태', [
            ('RECRUITING', '모집 중', 1),
            ('CLOSED', '모집 마감', 2),
            ('IN_PROGRESS', '진행 중', 3),
            ('FINISHED', '종료', 4),
            ('CANCELLED', '취소', 5),
            ('DELETED', '삭제 처리', 6),
        ]),
        ('MEETING_REQUEST_STATUS', '참가 신청 상태', [
            ('PENDING', '승인 대기', 1),
            ('APPROVED', '승인 완료', 2),
            ('REJECTED', '거절됨', 3),
            ('WITHDRAWN', '철회됨', 4),
        ]),
        ('PARTICIPANT_STATUS', '참가자 확정 상태', [
            ('JOINED', '참여 확정', 1),
            ('CANCELLED', '참여 확정 후 취소', 2),
            ('NOSHOW', '노쇼', 3),
            ('COMPLETED', '참여 완료', 4),
        ]),
        # 3. Notification Domain
        ('NOTIFICATIONS_CATEGORY', '알림 카테고리', [
            ('MATCHING_ALERT', '매칭 성공/실패 관련', 1),
            ('APPLICATION_ALERT', '모임 신청/취소 관련', 2),
            ('APPROVAL_ALERT', '승인/거절 관련', 3),
            ('MEETING_ALERT', '모임 정보 변경 및 공지', 4),
            ('CHAT_ALERT', '신규 채팅 메시지', 5),
            ('REMINDER_ALERT', '모임 전 리마인드', 6),
            ('MARKETING_ALERT', '이벤트 및 마케팅 정보', 7),
        ]),
        ('NOTIFICATIONS_TYPE', '발송 대상 범위', [
            ('ALL_NOTI', '전체 유저 대상', 1),
            ('MEETING_NOTI', '특정 모임 소속 유저 대상', 2),
            ('INDIVIDUAL_NOTI', '특정 단일 유저 대상', 3),
        ]),
        # 4. Item & Web3
        ('ITEM_ORIGIN', '아이템 출처', [
            ('DB', '일반 데이터베이스 아이템', 1),
            ('NFT', '온체인 블록체인 아이템', 2),
        ]),
        ('CONTRACT_TOKEN_STANDARD', '토큰 표준', [
            ('ERC1155', '멀티 토큰 표준', 1),
            ('ERC721', '비대체성 토큰 표준', 2),
        ]),
        # 5. Log & System
        ('LOG_GROUP', '로그 분류', [
            ('MEETING', '모임', 1),
            ('NOTI', '알림', 2),
            ('USER', '유저', 3),
            ('CHARACTER', '캐릭터', 4),
        ]),
        ('LOG_ACTION', '로그 액션', [
            ('CREATE', '생성', 1),
            ('CHANGE_STATUS', '상태 변경', 2),
            ('EQUIP', '장착', 3),
        ]),
        ('LOG_LEVEL', '로그 레벨', [
            ('DEBUG', '디버그', 1),
            ('INFO', '정보', 2),
            ('WARN', '경고', 3),
            ('ERROR', '오류', 4),
            ('FATAL', '치명적', 5),
        ]),
    ]

    for group_code, group_name, codes in groups_and_codes:
        group, _ = SystemCodeGroup.objects.get_or_create(
            group_code=group_code,
            defaults={'group_name': group_name}
        )
        for code, code_name, sort_order in codes:
            SystemCode.objects.get_or_create(
                group_code=group,
                code=code,
                defaults={'code_name': code_name, 'sort_order': sort_order, 'is_used': True}
            )


def reverse_seed(apps, schema_editor):
    """롤백: 시드 데이터 삭제."""
    SystemCode = apps.get_model('system', 'SystemCode')
    SystemCodeGroup = apps.get_model('system', 'SystemCodeGroup')

    group_codes = [
        'GENDER', 'USER_ROLE', 'OS_TYPE',
        'MEETING_TYPE', 'MEETING_STATUS', 'MEETING_REQUEST_STATUS', 'PARTICIPANT_STATUS',
        'NOTIFICATIONS_CATEGORY', 'NOTIFICATIONS_TYPE',
        'ITEM_ORIGIN', 'CONTRACT_TOKEN_STANDARD',
        'LOG_GROUP', 'LOG_ACTION', 'LOG_LEVEL',
    ]
    SystemCode.objects.filter(group_code__group_code__in=group_codes).delete()
    SystemCodeGroup.objects.filter(group_code__in=group_codes).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('system', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_system_codes, reverse_seed),
    ]
