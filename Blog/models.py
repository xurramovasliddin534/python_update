from django.contrib.auth.models import User
from django.db import models

class BlogModel(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField()
    rasm = models.ImageField(upload_to='news/', blank=True, null=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title