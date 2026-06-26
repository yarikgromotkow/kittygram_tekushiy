"""Создаёт тестового пользователя, достижения и котиков.
Запуск: python load_test_data.py
"""
import os

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kittygram.settings')
django.setup()

from django.contrib.auth import get_user_model  # noqa: E402

from cats.models import Achievement, AchievementCat, Cat  # noqa: E402

User = get_user_model()


def run():
    user, _ = User.objects.get_or_create(
        username='testuser', defaults={'email': 'test@example.com'}
    )
    user.set_password('testpass123')
    user.save()

    ach_names = ['Поймал мышку', 'Уронил вазу', 'Покорил холодильник']
    achievements = [Achievement.objects.get_or_create(name=n)[0]
                    for n in ach_names]

    sample = [
        ('Мурзик', 'gray', 2020),
        ('Барсик', 'black', 2019),
        ('Снежок', 'white', 2021),
        ('Рыжик', 'orange', 2018),
        ('Пушок', 'white', 2022),
    ]
    for name, color, year in sample:
        cat, created = Cat.objects.get_or_create(
            name=name, owner=user,
            defaults={'color': color, 'birth_year': year},
        )
        if created:
            AchievementCat.objects.get_or_create(
                achievement=achievements[0], cat=cat
            )
    print(f'OK: пользователь testuser/testpass123, '
          f'котиков в базе: {Cat.objects.count()}')


if __name__ == '__main__':
    run()
