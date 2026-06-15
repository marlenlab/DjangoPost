from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self) -> str:
        return f"Category: {self.name}"

class Tags (models.Model):
    name = models.CharField(max_length=100)

    def __str__(self) -> str:
        return f"Tag: {self.name}"

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    rate = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tags, blank=True)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    image = models.ImageField(upload_to='posts/', null=True, blank=True)

    def __str__(self) -> str:
        return f"Post: {self.title}- {self.category}- {self.tags} "

    class Meta:
        ordering = ['-created_at']
