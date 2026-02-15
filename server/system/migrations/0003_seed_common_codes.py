# Generated manually

from django.db import migrations


def seed_common_codes(apps, schema_editor):
    """공통 코드 그룹 및 공통 코드 시드."""
    CommonCodeGroup = apps.get_model('system', 'CommonCodeGroup')
    CommonCode = apps.get_model('system', 'CommonCode')

    groups_and_codes = [
        # 1. User Identity
        ('MBTI', '성격 유형', [
            ('INTJ', 'INTJ', 1),
            ('INTP', 'INTP', 2),
            ('ENTJ', 'ENTJ', 3),
            ('ENTP', 'ENTP', 4),
            ('INFJ', 'INFJ', 5),
            ('INFP', 'INFP', 6),
            ('ENFJ', 'ENFJ', 7),
            ('ENFP', 'ENFP', 8),
            ('ISTJ', 'ISTJ', 9),
            ('ISFJ', 'ISFJ', 10),
            ('ESTJ', 'ESTJ', 11),
            ('ESFJ', 'ESFJ', 12),
            ('ISTP', 'ISTP', 13),
            ('ISFP', 'ISFP', 14),
            ('ESTP', 'ESTP', 15),
            ('ESFP', 'ESFP', 16),
        ]),
        ('OCCUPATION', '직업', []),
        ('INTEREST', '관심사/취미', []),
        # 2. Location
        ('COUNTRY_CODE', '국가 (ISO 3166-1 alpha-2)', [
            ('KR', '대한민국', 1),
            ('US', '미국', 2),
            ('JP', '일본', 3),
        ]),
        ('CITY_CODE', '도/시', []),
        ('DISTRICT_CODE', '군/구', []),
        # 3. Character Layer
        ('CHARACTER_LAYER', '캐릭터 레이어', [
            ('BACKGROUND', '배경', 0),
            ('BEHIND', '캐릭터 뒤쪽 소품', 1),
            ('BODY', '기본 신체', 2),
            ('TATTO', '문신/타투', 3),
            ('TOP', '상의', 4),
            ('OUTER', '아우터/겉옷', 5),
            ('NECK', '목장식/목걸이', 6),
            ('FACE_PAINTING', '페이스 페인팅', 7),
            ('MOUTH', '입 모양', 8),
            ('NOSE', '코 모양', 9),
            ('EYES', '눈/눈동자', 10),
            ('MOUTH_MASK', '입 주변 액세서리/마스크', 11),
            ('HAIR', '헤어스타일', 12),
            ('GLASSES', '안경/고글', 13),
            ('SPECIAL', '특수 효과/최상단 레이어', 14),
        ]),
    ]

    for group_code, group_name, codes in groups_and_codes:
        group, _ = CommonCodeGroup.objects.get_or_create(
            group_code=group_code,
            defaults={'group_name': group_name}
        )
        for code, code_name, sort_order in codes:
            CommonCode.objects.get_or_create(
                group_code=group,
                code=code,
                defaults={'code_name': code_name, 'sort_order': sort_order, 'is_used': True}
            )


def reverse_seed(apps, schema_editor):
    """롤백: 시드 데이터 삭제."""
    CommonCode = apps.get_model('system', 'CommonCode')
    CommonCodeGroup = apps.get_model('system', 'CommonCodeGroup')

    group_codes = [
        'MBTI', 'OCCUPATION', 'INTEREST',
        'COUNTRY_CODE', 'CITY_CODE', 'DISTRICT_CODE',
        'CHARACTER_LAYER',
    ]
    CommonCode.objects.filter(group_code__group_code__in=group_codes).delete()
    CommonCodeGroup.objects.filter(group_code__in=group_codes).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('system', '0002_seed_system_codes'),
    ]

    operations = [
        migrations.RunPython(seed_common_codes, reverse_seed),
    ]
