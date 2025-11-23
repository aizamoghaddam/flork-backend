from django.shortcuts import render
from rest_framework import generics, parsers
from .serializers import TeamSerializers
from .models import Team
from .services.views_service import Permissions

class TeamView(generics.ListCreateAPIView):
    queryset = Team.objects.all()
    serializer_class = TeamSerializers

    def get_permissions(self):
        return Permissions.get_permission(self.request.method)










