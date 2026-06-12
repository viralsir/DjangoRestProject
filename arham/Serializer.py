from rest_framework import serializers

from arham.models import course


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model=course
        fields='__all__'   #[]
