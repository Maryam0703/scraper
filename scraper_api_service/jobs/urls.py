from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import JobViewSet, SkillViewSet

router = DefaultRouter()
router.register(r'jobs', JobViewSet, basename='jobs')
router.register(r'skills', SkillViewSet, basename='skills')

urlpatterns = [
    path('', include(router.urls)),]