from django.db import models
from django.contrib.auth.models import User

class Lang(models.Model):
    name = models.CharField(max_length=50)
    code = models.CharField(max_length=5)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Card(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lang = models.ForeignKey(Lang, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    word = models.CharField(max_length=100)
    trans = models.CharField(max_length=200)
    example = models.TextField(blank=True)
    date = models.DateTimeField(auto_now_add=True)
    studied = models.BooleanField(default=False)  
    is_difficult = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username}: {self.word}"

class StandardCard(models.Model):
    lang = models.ForeignKey(Lang, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    word = models.CharField(max_length=100)
    trans = models.CharField(max_length=200)
    example = models.TextField(blank=True)

    def __str__(self):
        return f"{self.word} - {self.trans}"