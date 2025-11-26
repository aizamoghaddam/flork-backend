from rest_framework import serializers
from .models import AboutContent



class AboutSerializers(serializers.ModelSerializer):
    class Meta:
        model = AboutContent
        exclude = ['id']



