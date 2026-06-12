from django.shortcuts import render
from rest_framework import viewsets

from arham.Serializer import CourseSerializer
from arham.models import course


# Create your views here.
class CourseViewSet(viewsets.ModelViewSet):
    queryset = course.objects.all()
    serializer_class = CourseSerializer