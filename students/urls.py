from django.urls import path

from .views import (
    StudentListCreateAPIView,
    StudentDetailAPIView,
    StudentsByCourseAPIView
)

urlpatterns = [

    path(
        '',
        StudentListCreateAPIView.as_view(),
        name='student-list-create'
    ),

    path(
        '<int:pk>/',
        StudentDetailAPIView.as_view(),
        name='student-detail'
    ),

    path(
        'by-course/<int:course_id>/',
        StudentsByCourseAPIView.as_view(),
        name='students-by-course'
    ),

]