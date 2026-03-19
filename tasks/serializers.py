# Line 1: Django REST Framework (DRF) se 'serializers' module mangwana.
# Kyun? Taake hum SQL data ko JSON (Web language) mein badal sakein.
# Na likha to: Python ko pata hi nahi chalega ke 'serializers' kya cheez hai aur 'NameError' aa jayega.
from rest_framework import serializers

# Line 2: Apne 'tasks' app ke 'models.py' se 'Task' table (Model) ko yahan lana.
# Kyun? Kyunke hum ne isi Table ka data convert karna hai.
# Na likha to: Serializer ko pata nahi chalega ke kis data par kaam karna hai.
from .models import Task

# Line 3: Aik 'TaskSerializer' class banana jo 'ModelSerializer' ki taqat use kare.
# Kyun? Ye Django ka bana banaya tareeqa hai jo hamara kaam asaan aur fast karta hai.
# Na likha to: Humein har field (Title, Status, etc.) ke liye 10-10 line ka manual code likhna parta.
class TaskSerializer(serializers.ModelSerializer):
    
    # Line 4: Task ke Malik (Owner) ka 'username' dikhana, na ke uski 'ID'.
    # Kyun? User ko 'Admin' naam nazar aana chahiye, 'User ID: 1' nahi.
    # ReadOnly ka faida: Koi bahar se 'owner' ko change nahi kar sakta (Security).
    # Na likha to: API mein owner ki sirf ID (number) nazar aaye gi jo insaan ko samajh nahi aati.
    owner = serializers.ReadOnlyField(source='owner.username')

    # Line 5: 'Meta' class jo serializer ko mazeed maloomat deti hai.
    # Kyun? Ye batati hai ke kis Model ko use karna hai aur kaun si fields dikhani hain.
    # Na likha to: Serializer khali reh jayega aur koi data convert nahi hoga.
    class Meta:
        # Line 6: Batana ke hamara asal data 'Task' model mein hai.
        # Na likha to: Error aaye ga ke 'Model' missing hai.
        model = Task
        
        # Line 7: Un columns (fields) ki list jo hum 'Frontend' (ClickUp Dashboard) ko bhejna chahte hain.
        # Kyun? Security ke liye hum sirf zaroori data bhejte hain (saara database nahi kholte).
        # Na likha to: API koi bhi data return nahi karegi (khali JSON aaye ga).
        fields = ['id', 'title', 'description', 'status', 'priority', 'due_date', 'owner', 'created_at']