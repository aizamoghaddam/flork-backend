from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    bio = models.TextField()
    photo = models.ImageField(upload_to='team_image', blank=True, null=True)



