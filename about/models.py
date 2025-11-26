from django.db import models

class AboutContent(models.Model):
    title = models.CharField(max_length=100, unique=True)
    text = models.TextField()
    photo = models.ImageField(upload_to='about_image', blank=True, null=True)

    def __str__(self):
        return self.title


