from django.db import models
from django.contrib.auth.models import User
import uuid

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('food', 'Food & Dining'),
        ('transport', 'Transport'),
        ('academics', 'Academics'),
        ('leisure', 'Leisure'),
        ('other', 'Other'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.amount}"

class SecureNote(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField()                    # <-- Make sure this is here!
    pin_code = models.CharField(max_length=4)       # <-- Make sure this is here!
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class StudyTask(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    due_date = models.DateField()
    priority = models.CharField(
        max_length=1, 
        choices=[('3', 'High'), ('2', 'Medium'), ('1', 'Low')], 
        default='2'
    )
    # Add this line to fix the error
    completed = models.BooleanField(default=False) 

    def __str__(self):
        return self.title
class JobMarket(models.Model):
    title = models.CharField(max_length=100)
    # Changed 'help_comma' to 'help_text'
    required_skills = models.TextField(help_text="Enter skills separated by commas") 
    description = models.TextField()

    def __str__(self):
        return self.title

class ResumeProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # This was likely already correct, but double-check here too
    skills = models.TextField(help_text="Enter your skills separated by commas")