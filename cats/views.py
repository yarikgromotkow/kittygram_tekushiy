from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Achievement, Cat
from .permissions import OwnerOrReadOnly
from .serializers import AchievementSerializer, CatSerializer


class CatViewSet(viewsets.ModelViewSet):
    queryset = Cat.objects.all()
    serializer_class = CatSerializer
    permission_classes = (OwnerOrReadOnly,)
    filter_backends = (DjangoFilterBackend, filters.SearchFilter,
                       filters.OrderingFilter)
    filterset_fields = ('color', 'birth_year')
    search_fields = ('name',)
    ordering_fields = ('name', 'birth_year')
    ordering = ('name',)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @action(detail=False, url_path='recent-white-cats')
    def recent_white_cats(self, request):
        """Пять последних белых котиков."""
        cats = Cat.objects.filter(color__iexact='white').order_by('-id')[:5]
        serializer = self.get_serializer(cats, many=True)
        return Response(serializer.data)


class AchievementViewSet(viewsets.ModelViewSet):
    queryset = Achievement.objects.all()
    serializer_class = AchievementSerializer
