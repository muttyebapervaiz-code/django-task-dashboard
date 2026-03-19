# Line 1: Django aur DRF ke zaroori tools mangwana.
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet

# Line 2: Ek 'Router' banana jo khud hi URLs generate kare.
# Kyun? Taake humein har task ke liye alag se /create/, /delete/ nahi likhna parre.
router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')

# Line 3: Router ke banaye huye raste (URLs) ko activate karna.
urlpatterns = [
    path('', include(router.urls)),
]