from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import CommentViewSet, toogle_like, FavoriteViewSet

router = DefaultRouter()
router.register('comments', CommentViewSet)
router.register('favorite', FavoriteViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('like/<int:id>/', toogle_like)
]