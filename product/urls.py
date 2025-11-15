from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import ProductModelViewSet, CategoryModelViewSet

router = DefaultRouter()
router.register('product', ProductModelViewSet)
router.register('category', CategoryModelViewSet)

urlpatterns = [
    path('', include(router.urls))
]