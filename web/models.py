from django.db import models

class Resume(models.Model):
    url = models.URLField()
    title = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    file = models.FileField(upload_to='resume/',verbose_name='resume file', null=True, blank=True)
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
    

class Project(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(null= True, blank=True)
    url_site = models.URLField(null= True, blank=True)
    url_github = models.URLField(null= True, blank=True)
    tech_stack = models.TextField()
    features = models.TextField(null= True, blank=True)
    demo = models.FileField(null= True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f'{self.title} - {self.url_site}'
    
    
class Certifications(models.Model):
    title = models.CharField(max_length=255)
    get_from = models.CharField(max_length=255)
    tech = models.CharField(max_length=300)
    img = models.ImageField(null=True,blank=True)
    score = models.PositiveIntegerField()
    
    def __str__(self):
        return f'{self.title} - {self.get_from}'
    
    
class Experience(models.Model):
    job_title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    info = models.TextField()
    start_year =  models.DateField()
    end_year = models.DateField()
    still_work = models.BooleanField(default=False)
    
    def __str__(self):
        return f'{self.job_title} - {self.company}'

class Education(models.Model):
    title = models.CharField(max_length=255)
    degree = models.CharField(max_length=255)
    learn_from = models.CharField(max_length=300)
    start_year =  models.DateField()
    end_year = models.DateField()
    still_learn = models.BooleanField(default=False)
    
    def __str__(self):
        return f'{self.title} - {self.learn_from}'
    
    
class Category(models.Model):
    mode = models.CharField(max_length=255)
    
    def __str__(self):
        return self.mode
    
class Skills(models.Model):
    title = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    professionality = models.CharField(max_length=255)
    
    def __str__(self):
        return f'{self.title} - {self.category}'
    
class ContactForm(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()
    send_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateField(null=True, blank=True)
    
    def __str__(self):
        return f'{self.name} - {self.phone}'
    
    
