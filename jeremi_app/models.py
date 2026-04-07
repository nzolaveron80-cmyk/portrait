from django.db import models

# Create your models here.
class Utilisateur(models.Model):
    name = models.CharField(max_length=200)
    text =models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    codeqr = models.ImageField(blank=True, upload_to='codes/')
    client = models.CharField(max_length = 200,blank=True, null = True)
    portrait  = models.ImageField(upload_to='portrait/',blank = True)
    

    def __str__(self):
        return self.name


 