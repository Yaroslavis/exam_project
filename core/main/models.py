from django.db import models
from django.contrib.auth.models import User

class Application(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    course_name = models.CharField(max_length=255)
    start_date = models.DateField()
    payment_method = models.CharField(max_length=50)
    status = models.CharField(max_length=50, default="Новая")
    feedback = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.course_name}"
