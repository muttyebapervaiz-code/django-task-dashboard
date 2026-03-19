from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from rest_framework import viewsets, permissions
import json

# Hamare models aur serializers
from .models import Task
from .serializers import TaskSerializer

# --- 1. DASHBOARD VIEW ---
# @login_required ka matlab hai: Agar login nahi hai, to seedha /auth/ page par bhejo.
# Na likha to: Koi bhi hacker aapka dashboard dekh sakega.
@login_required(login_url='/auth/')
def dashboard(request):
    return render(request, 'index.html')

# --- 2. AUTH PAGE VIEW ---
# Ye function sirf 'auth.html' (Login/Register page) ko load karta hai.
def auth_page(request):
    if request.user.is_authenticated:
        return redirect('dashboard') # Agar pehle se login hai to dashboard bhej do
    return render(request, 'auth.html')

# --- 3. REGISTER LOGIC ---
# Naya user banane ke liye. User.objects.create_user use kiya hai taake password hash (secure) ho.
def register_user(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        if User.objects.filter(username=data['username']).exists():
            return JsonResponse({'error': 'Username pehle se maujood hai'}, status=400)
        
        user = User.objects.create_user(username=data['username'], password=data['password'])
        user.save()
        login(request, user) # Register hote hi login kar do
        return JsonResponse({'success': 'User ban gaya hai'})

# --- 4. LOGIN LOGIC ---
# Authenticate check karta hai ke username/password sahi hain ya nahi.
def login_user(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user = authenticate(username=data['username'], password=data['password'])
        if user:
            login(request, user)
            return JsonResponse({'success': 'Login ho gaye'})
        return JsonResponse({'error': 'Ghalat Username ya Password'}, status=400)

# --- 5. LOGOUT LOGIC ---
def logout_view(request):
    logout(request)
    return redirect('auth_page')

# --- 6. API VIEWSET (DRF) ---
class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Sirf login user ke tasks dikhao (Privacy)
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        # Task ke saath owner ka naam save karo
        serializer.save(owner=self.request.user)