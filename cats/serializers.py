import base64
import datetime as dt

import webcolors
from django.core.files.base import ContentFile
from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator

from .models import Achievement, AchievementCat, Cat


class Hex2NameColor(serializers.Field):
    """Принимает цвет в HEX, хранит человекочитаемое имя цвета."""

    def to_representation(self, value):
        return value

    def to_internal_value(self, data):
        try:
            data = webcolors.hex_to_name(data)
        except ValueError:
            raise serializers.ValidationError('Для этого цвета нет имени')
        return data


class Base64ImageField(serializers.ImageField):
    """Принимает изображение строкой base64."""

    def to_internal_value(self, data):
        if isinstance(data, str) and data.startswith('data:image'):
            fmt, imgstr = data.split(';base64,')
            ext = fmt.split('/')[-1]
            data = ContentFile(base64.b64decode(imgstr), name='temp.' + ext)
        return super().to_internal_value(data)


class AchievementSerializer(serializers.ModelSerializer):
    achievement_name = serializers.CharField(source='name')

    class Meta:
        model = Achievement
        fields = ('id', 'achievement_name')


class CatSerializer(serializers.ModelSerializer):
    achievements = AchievementSerializer(many=True, required=False)
    color = Hex2NameColor()
    age = serializers.SerializerMethodField()
    image = Base64ImageField(required=False, allow_null=True)
    owner = serializers.PrimaryKeyRelatedField(
        read_only=True, default=serializers.CurrentUserDefault()
    )

    class Meta:
        model = Cat
        fields = ('id', 'name', 'color', 'birth_year', 'achievements',
                  'owner', 'age', 'image')
        validators = [
            UniqueTogetherValidator(
                queryset=Cat.objects.all(),
                fields=('name', 'owner'),
                message='У вас уже есть кот с таким именем.',
            )
        ]

    def get_age(self, obj):
        return dt.datetime.now().year - obj.birth_year

    def validate_birth_year(self, value):
        year = dt.datetime.now().year
        if not (year - 40 < value <= year):
            raise serializers.ValidationError('Проверьте год рождения!')
        return value

    def validate(self, data):
        if data.get('color') and data.get('name') \
                and data['color'] == data['name']:
            raise serializers.ValidationError('Имя не может совпадать с цветом!')
        return data

    def _save_achievements(self, cat, achievements):
        for achievement in achievements:
            current, _ = Achievement.objects.get_or_create(**achievement)
            AchievementCat.objects.get_or_create(achievement=current, cat=cat)

    def create(self, validated_data):
        achievements = validated_data.pop('achievements', [])
        cat = Cat.objects.create(**validated_data)
        self._save_achievements(cat, achievements)
        return cat

    def update(self, instance, validated_data):
        achievements = validated_data.pop('achievements', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if achievements is not None:
            instance.achievements.clear()
            self._save_achievements(instance, achievements)
        return instance
