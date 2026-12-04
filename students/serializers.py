from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):

    course_name = serializers.CharField(
        source='course.course_name',
        read_only=True
    )

    class Meta:
        model = Student

        fields = [
            'id',
            'student_Name',
            'username',
            'enrollmentDate',
            'batch',
            'enrollmentNumber',
            'course',
            'course_name',
            'createdAt',
            'updatedAt'
        ]

        read_only_fields = [
            'id',
            'createdAt',
            'updatedAt',
        ]