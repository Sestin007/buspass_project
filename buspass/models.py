from django.db import models
from django.contrib.auth.models import User


class Route(models.Model):
    from_location = models.CharField(max_length=100)
    to_location = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.from_location} → {self.to_location}"


# 🔥 Student Verification Model
class StudentVerification(models.Model):
    register_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    def str(self):
        return f"{self.register_number} - {self.name}"


# 🔥 NEW ADMIN MODEL (as you wanted)
class AdminUser(models.Model):
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=100)

    def str(self):
        return self.username


class BusPass(models.Model):
    STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('Paid', 'Paid'),
    ('Approved', 'Approved'),
    ('Rejected', 'Rejected'),
]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentVerification, on_delete=models.CASCADE, null=True)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    pass_id = models.CharField(max_length=50, blank=True, null=True)

    def str(self):
        return f"{self.user.username} - {self.status}"