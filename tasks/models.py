from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    # Task ke statuses (ClickUp style workflow)
    STATUS_CHOICES = [
        ('TODO', 'To-Do'),
        ('IN_PROGRESS', 'In-Progress'),
        ('REVIEW', 'Review'),
        ('COMPLETED', 'Completed'),
    ]

    # Task ki ahmiyat (Priority)
    PRIORITY_CHOICES = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
    ]

    # owner: Batata hai ke ye task kis user ka hai (Security & Privacy)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    
    # title: Task ka naam
    title = models.CharField(max_length=255)
    
    # description: Task ki mazeed tafseelat (Optional)
    description = models.TextField(blank=True)
    
    # status: Abhi task kis stage par hai
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='TODO')
    
    # priority: Task kitna zaroori hai
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='MEDIUM')
    
    # due_date: Task kab tak khatam karna hai
    due_date = models.DateTimeField(null=True, blank=True)
    
    # created_at: Task banne ka waqt (Autometic record hota hai)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
