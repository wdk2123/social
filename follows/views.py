from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter

from .models import Follow
from .serializers import FollowSerializer
from .permissions import IsFollowOwnerOrReadOnly

class FollowViewSet(viewsets.ModelViewSet):
    queryset = Follow.objects.all().select_related('follower', 'following')
    serializer_class = FollowSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsFollowOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['follower', 'following']
    ordering_fields = ['created_at']
    http_method_names = ['get', 'post', 'delete', 'head', 'options']

    def perform_create(self, serializer):
        serializer.save(follower=self.request.user)