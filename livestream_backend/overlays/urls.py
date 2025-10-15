from django.urls import path, include
from rest_framework import routers
from .views import OverlayViewSet

router = routers.DefaultRouter()
router.register(r'' , OverlayViewSet)
urlpatterns = [
    path('', include(router.urls)),
]
