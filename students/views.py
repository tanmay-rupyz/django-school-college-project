from django.db.migrations import serializer
from django.shortcuts import get_object_or_404
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from accounts.permission import IsStudent
from accounts.permission import IsAdmin
from rest_framework.decorators import api_view, permission_classes
from .models import Student
from .serializers import StudentSerializer
from courses.models import Course
from django.http import JsonResponse
@permission_classes([IsAdmin])
class StudentListCreateAPIView(APIView):
    def get(self, request):

        students = Student.objects.select_related('course').all()

        student_name = request.query_params.get('student_name')
        batch = request.query_params.get('batch')
        enrollment_number = request.query_params.get('enrollmentNumber')
        course_id = request.query_params.get('course_id')

        if student_name:
            students = students.filter(
                student_Name__icontains=student_name
            )

        if batch:
            students = students.filter(
                batch__icontains=batch
            )

        if enrollment_number:
            students = students.filter(
                enrollmentNumber__icontains=enrollment_number
            )

        if course_id:
            students = students.filter(
                course_id=course_id
            )

        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)

    def post(self, request):

        serializer = StudentSerializer(data=request.data)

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
@permission_classes([IsAdmin])
class StudentDetailAPIView(APIView):

    def get(self, request, pk):

        student = get_object_or_404(
            Student.objects.select_related('course'),
            pk=pk
        )

        serializer = StudentSerializer(student)

        return Response(serializer.data)

    def put(self, request, pk):

        student = get_object_or_404(Student, pk=pk)
        
        serializer = StudentSerializer(
            student,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()
            
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):

        student = get_object_or_404(Student, pk=pk)

        serializer = StudentSerializer(
            student,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@permission_classes([IsAdmin])
class StudentsByCourseAPIView(APIView):

    def get(self, request, course_id):

        course = get_object_or_404(Course, pk=course_id)

        students = Student.objects.filter(
            course=course
        ).select_related('course')

        student_name = request.query_params.get('student_name')
        batch = request.query_params.get('batch')

        if student_name:
            students = students.filter(
                student_Name__icontains=student_name
            )

        if batch:
            students = students.filter(
                batch__icontains=batch
            )

        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)
    
@permission_classes([IsStudent])
class StudentProfileAPIView(APIView):

    def get(self, request):

        username = request.user.username

        student = get_object_or_404(
            Student.objects.select_related('course'),
            username=username
        )

        serializer = StudentSerializer(student)

        return Response(serializer.data)



@api_view(['GET'])
@permission_classes([AllowAny])
def health_check(request):
    return JsonResponse({'status': 'ok'})