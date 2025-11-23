from django.shortcuts import render
from rest_framework import generics
from .models import Contact
from .serializers import ContactSerializers
from rest_framework import permissions

class ContactView(generics.CreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializers
    permission_classes = [permissions.IsAuthenticated]


