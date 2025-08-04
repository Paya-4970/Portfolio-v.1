from django.db import models

class Resume(models.Model):
    url = models.URLField()
    title = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    from_site = models.CharField(max_length=500)
    
    def __str__(self):
        return f'{self.title} - {self.url}'


class Profile(models.Model):
    name = models.CharField(max_length=255)
    age = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    bio = models.TextField(null= True, blank=True)
    profile_pic = models.ImageField(null= True, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=500)
    resume = models.ManyToManyField(Resume)
    created_at = models.DateTimeField(auto_now_add=True)
    location = models.TextField()
    
    def __str__(self):
        return f'{self.name} - {self.age}'
    
