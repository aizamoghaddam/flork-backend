from rest_framework import serializers
from .models import Team


class TeamSerializers(serializers.ModelSerializer):
    class Meta:
        model = Team
        exclude = ['id']


