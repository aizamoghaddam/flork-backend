from django.shortcuts import render
from rest_framework import generics
from .models import AboutContent
from.serializers import AboutSerializers
from rest_framework import permissions

class AboutCLView(generics.ListCreateAPIView):
    queryset = AboutContent.objects.all()
    serializer_class = AboutSerializers
    permission_classes = [permissions.IsAdminUser]



class AboutRView(generics.RetrieveAPIView):
    queryset = AboutContent.objects.all()
    serializer_class = AboutSerializers
    lookup_field = 'title'
    permission_classes = [permissions.AllowAny]

