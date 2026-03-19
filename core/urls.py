from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from tasks.views import TaskViewSet, dashboard, auth_page, register_user, login_user, logout_view

# 1. API ke liye Router set karna
router = routers.DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    # Admin Panel (Sirf aapke liye)
    path('admin/', admin.site.urls),

    # Main Dashboard (Pehla page)
    path('', dashboard, name='dashboard'),

    # --- NAYE RASTE (AUTH SYSTEM) ---
    # Kyun? Taake user apna account bana sake aur login kar sake.
    path('auth/', auth_page, name='auth_page'), 
    
    # API endpoints jo JavaScript ke fetch() ke sath kaam karengi
    path('api/register/', register_user),
    path('api/login/', login_user),
    
    # Logout ka function
    path('logout/', logout_view, name='logout'),

    # Tasks ki API (Data mangwane ke liye)
    path('api/', include(router.urls)),
]