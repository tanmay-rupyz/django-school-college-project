from django.urls import path

from .views import (
    StudentListCreateAPIView,
    StudentDetailAPIView,
    StudentsByCourseAPIView,
    StudentProfileAPIView
)

urlpatterns = [

    path(
        'admin/',
        StudentListCreateAPIView.as_view(),
        name='student-list-create'
    ),

    path(
        'admin/<int:pk>/',
        StudentDetailAPIView.as_view(),
        name='student-detail'
    ),

    path(
        'admin/by-course/<int:course_id>/',
        StudentsByCourseAPIView.as_view(),
        name='students-by-course'
    ),

    path('profile',StudentProfileAPIView.as_view())

]