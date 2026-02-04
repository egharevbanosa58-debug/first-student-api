from django.shortcuts import render

from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

# Create your views here.
 
class StudentViewset(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    # permission_classes = [IsAuthenticatedOrReadOnly]    # Optional : To restrict write actions