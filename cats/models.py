from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Achievement(models.Model):
    name = models.CharField('Название достижения', max_length=64)

    class Meta:
        verbose_name = 'Достижение'
        verbose_name_plural = 'Достижения'

    def __str__(self):
        return self.name


class Cat(models.Model):
    name = models.CharField('Имя', max_length=16)
    color = models.CharField('Цвет', max_length=16)
    birth_year = models.IntegerField('Год рождения')
    owner = models.ForeignKey(
        User, verbose_name='Владелец', related_name='cats',
        on_delete=models.CASCADE,
    )
    achievements = models.ManyToManyField(
        Achievement, through='AchievementCat',
        verbose_name='Достижения', blank=True,
    )
    image = models.ImageField(
        'Фото', upload_to='cats/images/', null=True, blank=True, default=None,
    )

    class Meta:
        verbose_name = 'Кот'
        verbose_name_plural = 'Коты'
        constraints = [
            models.UniqueConstraint(
                fields=['name', 'owner'], name='unique_name_owner'
            )
        ]

    def __str__(self):
        return self.name


class AchievementCat(models.Model):
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)
    cat = models.ForeignKey(Cat, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.achievement} {self.cat}'
