from django.db import models

# Create your models here.
# class Project(models.Model):
#     title = models.CharField(max_length=200)
#     description = models.TextField()
#     technologies = models.CharField(max_length=200)
#     github_link = models.URLField(blank=True, null=True)
#     live_demo = models.URLField(blank=True, null=True)

#     def __str__(self):
#         return self.title

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()  
    number = models.CharField(max_length=15, blank=True, null=True) 
    message = models.TextField() 

    def __str__(self):
        return f"{self.name} - {self.email} - {self.number}"  # String representation for the admin panel