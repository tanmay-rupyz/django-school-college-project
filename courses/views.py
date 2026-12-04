from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import permission_classes
from accounts.permission import IsAdmin
from accounts.permission import IsStudent
from .models import Course
from .serializers import CourseSerializer

@permission_classes([IsAdmin])
class CourseListCreateAPIView(APIView):

    def get(self, request):

        courses = Course.objects.all()

        course_name = request.query_params.get('course_name')

        if course_name:
            courses = courses.filter(
                course_name__icontains=course_name
            )

        serializer = CourseSerializer(courses, many=True)

        return Response(serializer.data)

    def post(self, request):

        serializer = CourseSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@permission_classes([IsStudent])
class StudentCourseListAPIView(APIView):

    def get(self, request):

        courses = Course.objects.all()

        course_name = request.query_params.get('course_name')

        if course_name:
            courses = courses.filter(
                course_name__icontains=course_name
            )

        serializer = CourseSerializer(courses, many=True)
        print(request.user) 
        return Response(serializer.data)


@permission_classes([IsAdmin])
class CourseDetailAPIView(APIView):

    def get(self, request, pk):

        course = get_object_or_404(Course, pk=pk)

        serializer = CourseSerializer(course)

        return Response(serializer.data)

    def put(self, request, pk):

        course = get_object_or_404(Course, pk=pk)

        serializer = CourseSerializer(
            course,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
